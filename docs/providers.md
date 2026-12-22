# 🔑 Providers and keys

These are the providers the router knows. Free tiers, limits, model names and
data policies change often: check each site before you rely on it.

| Provider | Where to sign up | Line in `.env` |
|---|---|---|
| AxForge | https://axforge.ai | `AXFORGE_API_KEY` |
| Cloudflare Workers AI | https://dash.cloudflare.com | `CLOUDFLARE_API_KEY` and `CLOUDFLARE_ACCOUNT_ID` |
| Google AI Studio | https://aistudio.google.com/apikey | `GOOGLE_API_KEY` |
| OpenRouter | https://openrouter.ai/settings/keys | `OPENROUTER_API_KEY` |
| NVIDIA | https://build.nvidia.com | `NVIDIA_API_KEY` |
| Gonka | https://gonkabroker.com | `GONKA_API_KEY` |
| Kilo | https://kilo.ai | `KILO_API_KEY` |
| Groq | https://console.groq.com/keys | `GROQ_API_KEY` |

One key is enough to start (Groq's small limit only fits short sessions). More keys mean less waiting. Use one account per
provider and respect its terms.

Before adding a key, read whether the provider stores your text or trains on it.
Free and go-between services may log or train on what you send.

## 🆓 Why free tiers

It is a temporary way to keep costs at zero. A later update will support an
official paid API.

## 🧙 A bigger model for hard problems

The plan is to send stuck problems to a stronger model. Some cloud platforms,
such as [Azure](https://azure.microsoft.com/free), offer free credit, for
example US$100 in some programs, that could pay for this. Check which models
your account and region allow. This part is not included yet.
