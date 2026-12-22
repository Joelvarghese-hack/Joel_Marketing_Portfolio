# tools

Helper scripts that are not part of the website. Cloudflare does not upload this folder (see `.assetsignore`).

## astra.py: GPT 6.3 Astra through APIPod

A small command-line client for APIPod's OpenAI-compatible Chat Completions API (`https://api.apipod.ai/v1`), set to the model `gpt-6.3-astra`. It needs only Python 3, no packages.

```bash
python3 tools/astra.py --smoke                                   # check key, network and model
python3 tools/astra.py "Give me three hooks for a Kingston café reel"
python3 tools/astra.py --effort high --system "You are a sharp copy editor." "Tighten: ..."
cat notes.txt | python3 tools/astra.py "Summarise these notes in five bullets"
```

### The API key

The script reads the key from `APIPOD_API_KEY`. Never put the key in a file in this repo, because the repo is public.

- **On your own computer:** run `export APIPOD_API_KEY=...` in your shell, or use your password manager or secret store. Create keys at https://www.apipod.ai/console/api-keys.
- **In the Claude cloud environment ("Work"):** the key is already saved as a network secret for `api.apipod.ai`, and the proxy adds it to every request. Any placeholder value works:

  ```bash
  APIPOD_API_KEY=sk-proxy-injected-placeholder python3 tools/astra.py --smoke
  ```

### Options

| Option | What it does |
| - | - |
| `--effort low\|medium\|high\|xhigh\|max` | Reasoning effort. The default is `medium`. Higher effort is slower and uses more tokens. `none` is not allowed for this model. |
| `--system "..."` | Adds a system message. |
| `--no-stream` | Waits for the whole reply. APIPod stops non-streaming requests on `api.apipod.ai` after 120 seconds, so use streaming (the default) for long tasks. |
| `APIPOD_MODEL` | Uses another APIPod model ID, for example `gpt-6.2-astra`. |
| `APIPOD_BASE_URL` | Uses another endpoint. APIPod's long-request host is `https://api-sync.apipod.ai/v1`. In the cloud environment, the key is only added for `api.apipod.ai`. |

### Cost

APIPod lists `gpt-6.3-astra` at $8 per million input tokens and $40 per million output tokens. A prompt over 272K input tokens is priced higher, and the price is tiered by input length. Check https://www.apipod.ai/pricing.md for current prices. The smoke test uses about 18 tokens, roughly $0.0003. The cost comes out of the same APIPod balance as the image and video credits.

Protocol notes from APIPod's docs (checked Dec 22, 2026):
- Auth uses the header `Authorization: Bearer <key>`.
- APIPod also serves this model over the OpenAI Responses API (`/v1`), the Anthropic Messages API (`https://api.apipod.ai`) and the Gemini API (`/v1beta`).
- This script uses Chat Completions because it is the simplest of these and was tested end to end.
