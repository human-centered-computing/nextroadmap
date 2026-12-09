# Human AI — zero-spend options / Sıfır harcamalı seçenekler

Reviewed 2026-12-09. Planning inventory, not an approved provider list. No spend, billing enrollment, applications or data transfer are authorized by this inventory.

| Candidate | What is free or subsidized | Use and limits |
|---|---|---|
| [llama.cpp](https://github.com/ggml-org/llama.cpp) with an appropriately licensed local model | No metered inference API payment on existing hardware; runtime and model licenses are separate | Preferred first route. Benchmark memory, speed and electricity on available hardware; local does not mean zero total cost. |
| [Gemini Developer API](https://ai.google.dev/gemini-api/docs/pricing) | Free tier on eligible models, with changing quotas | Synthetic or approved public samples only; Google's free-tier pricing page notes product-improvement use. Confirm terms before sending any data. |
| [GitHub Models](https://docs.github.com/en/github-models/prototyping-with-ai-models) | Rate-limited experimentation on eligible accounts | Verify model, organization policy and quota; no production dependency or enabled paid usage. |
| [Hugging Face Inference Providers](https://huggingface.co/docs/inference-providers/pricing) | Small monthly experiment credits | Suitable for limited comparisons; confirm whether billing is enabled and block calls before credit exhaustion. |
| [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/platform/pricing/) | Free-plan allocation with daily reset; model usage is metered | Optional hosted comparison; check current account limits and terms, and disable spending/overage. |
| [OpenAI Researcher Access Program](https://openai.com/form/researcher-access-program/) | Application-based API credits, not a guaranteed free tier | Research scope and approval apply. Murat recalls an academic application; submission and award are not verified. A ChatGPT subscription does not supply API credits. |

**Build rule:** The inspectable core and manual review never depend on a credit grant or hosted model. Use a local provider first; use free hosted tiers only for short, approved comparisons. Route calls through a deny-by-default budget gateway with a zero monetary cap, smaller internal quotas than provider quotas, and explicit stop/fallback on exhaustion. Log usage without sensitive prompts. Do not add a payment method or silently upgrade. Verify region, academic eligibility, quotas, expiry, data terms, licenses and publication terms before adopting each provider. Keep research credit status separate from the decision to use a provider.

## Türkçe kısa özet

Önce mevcut donanımda, ücretli API gerektirmeyen bir çekirdek ve yerel model. Gemini, GitHub Models, Hugging Face ve Cloudflare’ın ücretsiz kotaları yalnızca sınırlı karşılaştırma için aday. OpenAI akademik kredisi başvuruya ve kabule bağlı; mevcut başvuru veya kredi durumu doğrulanmadı. Kota bittiğinde çağrı dursun ya da yerel modele dönsün; otomatik ödeme olmasın. Ücretsiz hizmetlere özel veya hassas belge göndermeyelim.