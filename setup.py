"""Claimzeph local demo. Python 3.10+ and Docker Compose v2.35+."""
import hashlib, json, os, re, secrets, shutil, subprocess, sys, tarfile, tempfile, time
from pathlib import Path
from urllib.request import urlopen
import webbrowser

BASE = Path(__file__).resolve().parent
HOME = BASE / ".claimzeph"
STACK = HOME / "docker"
VERSION = "1.21.1"
DIGEST = "0f4143643c3d36fe0a197a2cd1f2245512c44fcfc39ba493ad58cbcd1a24109a"
MODEL = "qwen3.5:2b"
URL = "http://127.0.0.1:18080"
COMPOSE = ["docker","compose","-p","claimzeph-local","-f","docker-compose.yaml","-f","qwen.yaml"]

def prepare(archive, dest):
    if hashlib.sha256(archive.read_bytes()).hexdigest()!=DIGEST:
        raise ValueError("Dify download checksum mismatch. Stopped before extraction.")
    prefix = f"dify-{VERSION}/docker/"
    with tarfile.open(archive) as src:
        for entry in src:
            if not entry.name.startswith(prefix) or not entry.isfile():
                continue
            name = entry.name[len(prefix):]
            if not name or any(x in name for x in (":","\\")) or ".." in Path(name).parts:
                raise ValueError("Unsafe archive path")
            file = dest / name
            if not file.resolve().is_relative_to(dest.resolve()):
                raise ValueError("Invalid archive")
            file.parent.mkdir(parents=True,exist_ok=True)
            with src.extractfile(entry) as source, file.open("wb") as out:
                shutil.copyfileobj(source,out)
            if entry.mode & 0o111:
                file.chmod(0o755)
    compose=dest/"docker-compose.yaml"
    template=compose.read_text(encoding="utf8")
    for key in ("EXPOSE_NGINX_PORT","EXPOSE_NGINX_SSL_PORT","EXPOSE_PLUGIN_DEBUGGING_PORT"):
        needle='"'+'$'+'{'+key+':-'
        if template.count(needle)!=1:
            raise ValueError("Unexpected upstream port configuration")
        template=template.replace(needle,'"127.0.0.1:'+needle[1:])
    compose.write_bytes(template.encode())
    (dest/"qwen.yaml").write_bytes(b"""services:
  claimzeph-ollama:
    image: ollama/ollama:latest
    volumes:
      - ./volumes/claimzeph-models:/root/.ollama
    environment:
      OLLAMA_NUM_PARALLEL: "1"
      OLLAMA_MAX_LOADED_MODELS: "1"
    restart: unless-stopped
""")
    values=dict(COMPOSE_PROFILES="weaviate,postgresql,collaboration",EXPOSE_NGINX_PORT="18080",
                EXPOSE_NGINX_SSL_PORT="18443",EXPOSE_PLUGIN_DEBUGGING_PORT="15003",
                SSRF_PROXY_ALLOW_PRIVATE_DOMAINS="claimzeph-ollama")
    for k in ("DB_PASSWORD","REDIS_PASSWORD","DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN","PLUGIN_DAEMON_KEY",
              "PLUGIN_DIFY_INNER_API_KEY","SANDBOX_API_KEY","WEAVIATE_API_KEY"):
        values[k]=secrets.token_hex(32)
    values["WEAVIATE_AUTHENTICATION_APIKEY_ALLOWED_KEYS"]=values["WEAVIATE_API_KEY"]
    values["CODE_EXECUTION_API_KEY"]=values["SANDBOX_API_KEY"]
    (dest/".env").write_text("".join(f"{k}={v}\n" for k,v in values.items()),encoding="utf8")
    (dest/"envs/security.env").write_text("SECRET_KEY="+secrets.token_hex(32)+"\nCODE_EXECUTION_API_KEY="+values["SANDBOX_API_KEY"]+"\n",encoding="utf8")
    for f in (dest/".env",dest/"envs/security.env"):
        f.chmod(0o600)

def install():
    if STACK.exists():
        if not all((STACK/p).is_file() for p in (".env","qwen.yaml","envs/security.env")):
            raise ValueError("Incomplete local setup. Restore missing configuration before retrying.")
        return
    HOME.mkdir(mode=0o700,exist_ok=True)
    print("Downloading Dify",VERSION,flush=True)
    with tempfile.TemporaryDirectory(dir=HOME) as temp:
        archive=Path(temp)/"release.tar.gz"
        with urlopen("https://codeload.github.com/langgenius/dify/tar.gz/refs/tags/"+VERSION,timeout=180) as r,archive.open("wb") as f:
            shutil.copyfileobj(r,f)
        prepare(archive,Path(temp)/"docker")
        (Path(temp)/"docker").rename(STACK)

def run(*args, capture=False):
    return subprocess.run(COMPOSE+list(args),cwd=STACK,check=True,stdout=subprocess.PIPE if capture else None,text=True).stdout

def main():
    action=sys.argv[1] if len(sys.argv)>1 else "start"
    if action not in ("start","stop","status","chat"):
        sys.exit("Usage: setup.py [start|stop|status|chat]")
    version=subprocess.check_output(["docker","compose","version","--short"],text=True)
    if tuple(map(int,re.findall(r"\d+",version)[:2])) < (2,35):
        sys.exit("Update Docker Compose to 2.35 or newer.")
    subprocess.run(["docker","info"],stdout=subprocess.DEVNULL,check=True)
    if action!="start":
        if not STACK.exists(): sys.exit("Run setup.py first.")
        if action=="chat": run("exec","claimzeph-ollama","ollama","run",MODEL)
        else: run("ps" if action=="status" else "stop")
        return
    install()
    cfg=json.loads(run("config","--format","json",capture=True))
    for service in cfg["services"].values():
        for port in service.get("ports",[]):
            if port.get("host_ip")!="127.0.0.1": sys.exit("Unexpected non-local port; stopped.")
    run("up","-d")
    for _ in range(30):
        try:
            models=run("exec","-T","claimzeph-ollama","ollama","list",capture=True)
            break
        except subprocess.CalledProcessError: time.sleep(2)
    else: sys.exit("Ollama did not start. Run setup.py status.")
    if MODEL not in [l.split()[0] for l in models.splitlines() if l.strip()]:
        run("exec","-T","claimzeph-ollama","ollama","pull",MODEL)
    run("exec","-T","claimzeph-ollama","ollama","show",MODEL)
    for _ in range(90):
        try:
            with urlopen(URL+"/console/api/setup",timeout=4) as r:
                status=json.load(r).get("step")
            break
        except (OSError,ValueError): time.sleep(3)
    else: sys.exit("Dify is still starting. Check setup.py status and retry.")
    link=URL+("/install" if status=="not_started" else "/apps")
    print("Dify:",link,"\nFirst use: create your local owner account. In Studio import",BASE/"claimzeph-qwen.yml","and click Preview.")
    webbrowser.open(link)

if __name__=="__main__":
    try: main()
    except (OSError,ValueError,subprocess.CalledProcessError) as error:
        sys.exit(f"Setup stopped: {error}. Check Docker, internet access and available disk space. Retry with the same command.")
