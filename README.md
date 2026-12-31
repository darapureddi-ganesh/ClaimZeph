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
| Private AI prototype | Dify connected to a locally served Qwen model. Live AI, personal policy analysis and PDF uploads are outside this public demo. |

## For a Dify operator

Visitors can skip this section. Dify is the only workflow platform used here.

1. Download the raw [claimzeph.yml](https://raw.githubusercontent.com/darapureddi-ganesh/ClaimZeph/main/claimzeph.yml). In Dify Studio import it as a new DSL app. Leave existing apps unchanged.
2. With the Dify code sandbox running, preview the app. Choose months and expenses, then select one of the suggested questions. For another scenario, start a fresh conversation. No model provider is needed for the sample rules.
3. Before publishing, check the examples above and an unsupported question. The template logic was tested independently. Import compatibility with your installation still needs verification.
4. To offer optional hosted chat, publish a separate public-safe Dify app on your India-hosted infrastructure. Keep private datasets disconnected. In index.html set the empty difyUrl constant to the published HTTPS web app URL. This reveals the optional chat link. Use only a public web app link and never place a service credential in this repository.

## Verification

Tested the browser controls at 375 px and 1280 px across 4 timing options × 3 expense amounts × 4 questions. Compared displayed headings and explanations against the JavaScript extracted from the Dify template. These tests check demo behavior only.

**Ganesh Darapureddi** · [Share feedback](https://github.com/darapureddi-ganesh/ClaimZeph/issues)

Use fictional examples in public issues. Keep personal information and policy documents private.
