# Claimzeph

**Can I use my insurance for cataract surgery this month?** Explore how a waiting period and a per-eye limit change the answer.

### [Try the interactive demo ↗](https://darapureddi-ganesh.github.io/ClaimZeph/)

Works in a phone or desktop browser. No account, software installation, API key or personal document required.

## Try it in 30 seconds

1. Start with **8 months** of cover. The fictional policy requires 12 months.
2. Switch to **12 months** and choose **How much could be covered?** With ₹45,000 of eligible expenses, ₹15,000 exceeds the sample ₹30,000 cap.
3. Change expenses to **₹18,000**. The ceiling follows the lower amount.
4. Ask about **room rent**. The policy says nothing about it, so the answer stays open.

Open **Read the full sample policy** to check the wording. The example assumes one eye and no prior claim for that eye this year. All figures are fictional.

## How it works

| Experience | What runs |
| --- | --- |
| Public explorer | Fixed rules in the browser. No uploads, model calls or account required. Download index.html to present offline. |
| [Dify Chatflow template](claimzeph.yml) | The same sample rules in a Dify Code node. Four supported questions, with a fallback for other input. |
| Private AI prototype | Use the included local launcher and Chatflow to run Qwen. Live AI, personal policy analysis and PDF uploads are outside this public demo. |

## Local setup

**Run Dify + Qwen on your computer**

**Windows** · Start Docker Desktop in Linux container mode. Install [Python 3.10+](https://www.python.org/downloads/) if needed. [Download the ZIP](https://github.com/darapureddi-ganesh/ClaimZeph/archive/refs/heads/main.zip), extract it to a short local path and double-click **Start-Claimzeph.cmd**.

**Terminal** · With Git, Python 3.10+ and Docker Compose 2.35+ available, run

```sh
git clone https://github.com/darapureddi-ganesh/ClaimZeph.git
cd ClaimZeph
python3 setup.py
```

Windows terminal users can use `py -3 setup.py` instead of `python3 setup.py`. First run needs internet for several GB of Docker images and the Qwen model. Allow extra time on a CPU. A 16 GB machine may need other workloads closed. No paid API key or separate Ollama installation is required.

### First launch

1. The launcher prepares a separate Dify 1.21.1 stack and pulls Qwen3.5 2B with Ollama. It opens [local Dify](http://127.0.0.1:18080) once the setup API responds.
2. Create a **local owner account**. In Studio choose **Import DSL file** and select **[claimzeph-qwen.yml](claimzeph-qwen.yml)** from the extracted repository. This is a one-time import. The other YAML is the fixed-rule sample.
3. Click **Preview** and ask “Is cataract surgery eligible after 8 months?” Check that it identifies the 12-month requirement. Try “Is room rent covered?” The sample has no room rent term.
4. Each question stands alone. Compare the AI answer with the three fictional clauses printed underneath. There is no document ingestion, trained insurance model or guaranteed citation verification here.

Dify handles the conversation and calls Ollama through its internal HTTP Request node. The workflow requires no model plugin. Ollama runs Qwen on CPU by default. The static GitHub Pages explorer remains independent of the local stack.

### Repeat use

| Command | Purpose |
|---|---|
| `python3 setup.py` | Start again with saved settings and cached weights |
| `python3 setup.py status` | See service state |
| `python3 setup.py chat` | Test the raw model in a terminal outside Dify |
| `python3 setup.py stop` | Stop only the demo stack and keep its data |

The launcher uses Docker project `claimzeph-local` and loopback ports 18080, 18443 and 15003. Run one copy at a time. It stores generated credentials and runtime data in ignored `.claimzeph/`. Keep this directory private and never share it. Use synthetic examples only. This local developer setup is unsuitable for internet exposure. The launcher checks the Dify archive digest and permits the Dify proxy to reach the internal `claimzeph-ollama` hostname. Docker image tags can change.

If setup fails, check Docker is running, Compose is current, ports are free and the disk has room. Retry the same command. If the workflow times out, run the chat test to warm Qwen, exit it with `/bye`, then retry Preview. If the browser does not open, visit the local URL above.

[Upstream Dify deployment](https://github.com/langgenius/dify/tree/1.21.1/docker) · [Qwen model](https://ollama.com/library/qwen3.5:2b) · [Ollama](https://github.com/ollama/ollama). Downloads remain subject to their respective licenses.

## Optional fixed-rule Dify walkthrough

Visitors can skip this section. Dify is the only workflow platform used here.

1. Download the raw [claimzeph.yml](https://raw.githubusercontent.com/darapureddi-ganesh/ClaimZeph/main/claimzeph.yml). In Dify Studio import it as a new DSL app. Leave existing apps unchanged.
2. With the Dify code sandbox running, preview the app. Choose months and expenses, then select one of the suggested questions. For another scenario, start a fresh conversation. No model provider is needed for the sample rules.
3. Before publishing, check the examples above and an unsupported question. The template logic was tested independently. Import compatibility with your installation still needs verification.
4. To offer optional hosted chat, publish a separate public-safe Dify app on your India-hosted infrastructure. Keep private datasets disconnected. In index.html set the empty difyUrl constant to the published HTTPS web app URL. This reveals the optional chat link. Use only a public web app link and never place a service credential in this repository.

## Verification

Tested the browser controls at 375 px and 1280 px across 4 timing options × 3 expense amounts × 4 questions. Compared displayed headings and explanations against the JavaScript extracted from the Dify template. These tests check demo behavior only. The local AI stack requires a Docker runtime for end-to-end verification.

**Ganesh Darapureddi** · [Share feedback](https://github.com/darapureddi-ganesh/ClaimZeph/issues)

Use fictional examples in public issues. Keep personal information and policy documents private.
