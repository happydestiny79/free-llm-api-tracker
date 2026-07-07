# Free LLM API Tracker

**Permanently free (or strong free-tier) LLM APIs with live validation.**

All endpoints are OpenAI SDK-compatible unless noted.  
Strict focus on **permanent free tiers only** (no trial credits that expire).  
Every entry includes rate limits, modality, and "Last Verified" timestamps.

## Why This Repo?

Existing lists are either too broad (mixing trials), outdated, or lack automation.  
This tracker aims to be the canonical source by combining:

- Strict permanent-free filter
- Automated daily validation via GitHub Actions
- OpenAI SDK compatibility matrix
- Multimodal coverage (text + vision + audio)
- Community-contributable `data/providers.json`

## Quick Start

```bash
# Example: GitHub Models (zero friction)
export GITHUB_TOKEN=your_token
curl -X POST https://models.github.ai/inference/chat/completions \
  -H "Authorization: Bearer $GITHUB_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"model":"gpt-4o","messages":[{"role":"user","content":"Hello"}]}'
```

See the table below for all providers.

## Providers (Permanent Free / Strong Free Tier)

| Provider              | Base URL                                      | Key Models                                      | RPM / RPD / TPM                  | Modality                  | Notes                                      | Last Verified |
|-----------------------|-----------------------------------------------|-------------------------------------------------|----------------------------------|---------------------------|--------------------------------------------|---------------|
| **GitHub Models**    | `https://models.github.ai/inference`         | gpt-4o, gpt-4.1-mini, gpt-5, Llama-4-Scout/Maverick, Meta-Llama-3.3-70B, DeepSeek-R1, Mistral-Small-3.1 +35 more | 10–15 RPM, 50–150 RPD           | Text + Vision            | Free for all GitHub accounts. Best zero-friction starting point for agents. | 2026-07-07 |
| **Groq**             | `https://api.groq.com/openai/v1`             | llama-3.3-70b-versatile, llama-4-scout, qwen3-32b, gpt-oss-120b | 30 RPM, 1,000 RPD               | Text + Vision            | Extremely fast LPU inference. Ideal for agent loops. | 2026-07-07 |
| **Google AI Studio** | `https://generativelanguage.googleapis.com/v1beta` | Gemini 3.5 Flash, Gemini 2.5 Flash/Pro, Gemini 3.1 Flash-Lite | 5–30 RPM, 50–1,500 RPD          | Text + Image + Audio + Video | Best multimodal free tier. 1M–2M context. Top for research & vision. | 2026-07-07 |
| **OpenRouter (free)**| `https://openrouter.ai/api/v1`               | Llama 3.3 70B, DeepSeek, Qwen, Gemma, Nemotron, Hermes 3 405B + many | 20 RPM, 50 RPD (higher with top-up) | Text + Vision            | Single key for dozens of free models. Great for routing/fallbacks. | 2026-07-07 |
| **Cerebras**         | `https://api.cerebras.ai/v1`                 | gpt-oss-120b, zai-glm-4.7                       | 10–30 RPM, 1M TPD               | Text                     | Ultra-fast large models. Strong daily volume. | 2026-07-07 |
| **Mistral**          | `https://api.mistral.ai/v1`                  | Mistral Large 3, Small 4, Medium 3.5, Codestral, Pixtral Large | ~1 RPS, 500K TPM, ~1B tok/mo    | Text + Image + Code      | Strong code + vision. European privacy. | 2026-07-07 |
| **Cloudflare Workers AI** | `https://api.cloudflare.com/client/v4/accounts/{id}/ai/run` | 50+ models (Llama 3.3/4, Qwen, Mistral, Gemma, etc.) | 10K neurons/day                 | Text + Image + Audio + Embeddings | Edge inference. Very low latency. | 2026-07-07 |
| **Hugging Face**     | `https://router.huggingface.co/v1`           | Thousands (Llama, Mistral, Qwen, Phi, community) | 100K credits/month              | Text + Image + Audio + Embeddings | Routes to many backends. | 2026-07-07 |
| **NVIDIA NIM**       | `https://integrate.api.nvidia.com/v1`        | 100+ open + proprietary models                  | 40 RPM                          | Text + Vision            | Requires NVIDIA Developer account. | 2026-07-07 |
| **LLM7.io**          | `https://api.llm7.io/v1`                     | DeepSeek R1/V3, Gemini Flash, GPT-4o-mini, Mistral, Qwen Coder +24 more | 30 RPM (120 with token)         | Text + Vision            | Zero-friction, no registration for basic use. | 2026-07-07 |

**Supporting / Niche**:
- **Cohere** (`https://api.cohere.com/v2`): 20 RPM, 1K req/mo (Command A/R+). Good for RAG.
- **Zhipu AI (GLM)** (`https://open.bigmodel.cn/api/paas/v4`): Permanent free Flash models.

## Automated Validation

This repo runs a daily GitHub Action that:
- Pings every OpenAI-compatible endpoint
- Updates "Last Verified" timestamps
- Marks dead or changed endpoints
- Generates fresh tables from `data/providers.json`

See `.github/workflows/validate.yml` and `scripts/validate.py`.

## Contributing

1. Edit `data/providers.json` (source of truth)
2. Run the validation script locally if possible
3. Open a PR with clear notes on rate limits / new endpoints
4. Only submit **permanent free** tiers (no trials that expire)

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## Sources & Credits

Normalized and cross-verified from:
- mnfst/awesome-free-llm-apis
- cheahjs/free-llm-api-resources
- abbosaliboev/free-ai-bible
- Official provider docs (July 2026)

## License

MIT — feel free to use, fork, and build agents on top of this data.

---

**Goal**: Become the most trusted, automated, and agent-friendly free LLM API tracker on GitHub. Star it if this saves you money or time!