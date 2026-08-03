# What is Foundry Local?

Foundry Local is Microsoft's end-to-end local AI solution. It provides a lightweight runtime and SDK for running large language models completely on a user's device, backed by a curated catalog of optimized models.

No cloud account and no GPU are required. Foundry Local automatically downloads and manages models, and runs inference using whatever acceleration is available on the device — CPU, GPU, or NPU — so applications can deliver local, offline AI with zero network calls at inference time.

Foundry Local supports Windows, macOS, and Linux. It exposes an OpenAI-compatible local endpoint, so existing code written against the OpenAI Python SDK can typically be pointed at Foundry Local with only the base URL changed.

## Installing Foundry Local

Foundry Local can be installed via the official installer for your platform, or via package managers such as winget (Windows) or Homebrew (macOS). After installation, the `foundry` CLI is available for managing models, for example `foundry model list` to see installed models and `foundry model run <alias>` to test one interactively.

## Why it matters for this project

Because Foundry Local runs entirely on-device, our Q&A assistant has zero dependency on an internet connection once documents are ingested and models are downloaded. This makes it ideal for a summer school project: students can develop and demo their assistant without worrying about API keys, rate limits, or connectivity.
