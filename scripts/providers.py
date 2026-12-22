"""Providers in the order they are tried. Limits and model names change often:
check each provider's own pages before you rely on them."""


def provider(name, key, base, model, context, max_output=12_000, **limits):
    return {"name": name, "key": key, "base": base, "model": model, "context": context,
            "max_output": max_output, "limits": limits}


PROVIDERS = [
    provider("axforge", "AXFORGE_API_KEY", "https://api.axforge.ai/v1", "qwen3.8-27b", 262_000, tokens_per_month=3_000_000),
    provider("cloudflare", "CLOUDFLARE_API_KEY", "https://api.cloudflare.com/client/v4/accounts/{account}/ai/v1",
             "@cf/openai/gpt-oss-120b", 128_000),
    provider("google", "GOOGLE_API_KEY", "https://generativelanguage.googleapis.com/v1beta/openai",
             "gemini-3.5-flash-lite", 1_000_000),
    provider("openrouter", "OPENROUTER_API_KEY", "https://openrouter.ai/api/v1", "nvidia/nemotron-3.5-lightning:free",
             1_000_000, requests_per_minute=20, requests_per_day=50),
    provider("nvidia", "NVIDIA_API_KEY", "https://integrate.api.nvidia.com/v1",
             "nvidia/nemotron-3.5-super-vl-120b-a12b", 128_000),
    provider("gonka", "GONKA_API_KEY", "https://proxy.gonkabroker.com/v1", "zai-org/GLM-5.3-Flash", 200_000,
             tokens_per_month=1_000_000),
    provider("kilo", "KILO_API_KEY", "https://api.kilo.ai/api/gateway", "kilo-auto/free", 128_000,
             requests_per_hour=200),
    provider("groq", "GROQ_API_KEY", "https://api.groq.com/openai/v1", "openai/gpt-oss-120b", 131_000,
             max_output=3_000,  # its per-minute limit is small: only short sessions fit
             requests_per_minute=10, requests_per_day=100, tokens_per_minute=8_000, tokens_per_day=200_000),
]
