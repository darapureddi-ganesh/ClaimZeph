# Claimzeph
### Understand your insurance before you need to claim.

A policyholder planning cataract surgery might find a benefit limit on one page and a waiting period on another. Claimzeph aims to bring both conditions into one plain-language answer and show the wording behind it.



## Try the demo in one minute

Download this repository and open `index.html` in a browser. No account, installation or internet connection is required after download.

1. Start at **8 months**. The sample requires 12 completed months of continuous cover.
2. Switch to **12 months**. The waiting condition is now met. Check the separate benefit limit.
3. Select **Start date unknown**. The demo asks for the missing information.
4. Select **room rent**. The sample is silent, so the demo gives no figure.

All terms are fictional. The public demo uses fixed rules. It does not process personal documents, run a model or determine claim eligibility.

## Engineering progress

| Component | Status |
|---|---|
| Local research prototype | Extracted and indexed 2,350 pages. Tested a general insurance question using SQLite search, FastAPI, n8n and local Qwen inference through llama.cpp. |
| Separate Dify experiment | Local Qwen chat tested. Knowledge retrieval integration remains in progress. |
| Public showcase | Interactive sample with source clauses, waiting-period logic and missing-information handling. |
| Planned product | Private policy uploads, document-specific search, verified clause references and India-hosted processing. |

The local test demonstrates a retrieval and generation workflow. Accuracy across policy types has yet to be measured. This repository contains only the showcase. The private index, source documents, credentials and model files are excluded.

## Founder

**Ganesh Darapureddi** · General insurance, healthcare claims and business analytics.

Feedback welcome through GitHub Issues. Please use fictional examples and keep personal, medical and policy details private.
