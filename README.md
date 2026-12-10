<p align="center"><img src="assets/banner.svg" alt="Slengani — GT WALKER" width="100%"></p>
<p align="center"><a href="https://github.com/GlebTerehov/Slengani"><img src="assets/lang-en-active.svg" width="146" alt="English"></a>&nbsp;<a href="https://github.com/GlebTerehov/Slengani/blob/main/README.ru.md"><img src="assets/lang-ru-idle.svg" width="146" alt="Русский"></a></p>
<p align="center"><a href="https://t.me/slengani_bot"><img src="assets/slengani-telegram.svg" width="224" alt="Open Slengani in Telegram"></a></p>
<p align="center"><img src="https://img.shields.io/badge/Python-3.11-133e30?logo=python&logoColor=white" alt="Python 3.11"> <img src="https://img.shields.io/badge/aiogram-3-133e30" alt="aiogram 3"> <img src="https://img.shields.io/badge/Redis-7-133e30?logo=redis&logoColor=white" alt="Redis 7"> <img src="https://img.shields.io/badge/Docker-Compose-133e30?logo=docker&logoColor=white" alt="Docker Compose"></p>

# Slengani — your message, a different personality

Slengani is a Russian-language AI-powered Telegram bot that rewrites everyday messages in character-inspired styles. Its main feature is **inline mode**: transform text directly inside any chat without copying messages from a separate bot conversation.

## Try it

1. Open [@slengani_bot](https://t.me/slengani_bot), start the bot and review its privacy policy.
2. In any chat, type `@slengani_bot царь Я задержусь на десять минут` (roughly: “Tsar, I’ll be ten minutes late”).
3. Select a generated result and send it.

> This is an example query, not a recorded result. The bot interface and character styles are currently Russian-only; the English documentation is intended for developers.

## Features

- 17 character styles with separate prompts; three base styles available without keys.
- Inline generation through DeepSeek, request debouncing and Redis result caching.
- Referral links, character unlock keys, VIP access and owner statistics.
- Restricted testing mode and deployment-specific configuration.
- Optional existing payment module with ownership, amount and currency validation and atomic Redis grants.

## Self-hosting

You need Docker with Compose, a token from [BotFather](https://t.me/BotFather), a DeepSeek API key, your own numeric Telegram user ID and an HTTPS URL for your privacy policy. Enable inline mode using `/setinline` in BotFather.

```bash
git clone https://github.com/GlebTerehov/Slengani.git
cd Slengani
cp .env.example .env
```

On Windows PowerShell, use `Copy-Item .env.example .env` instead of `cp` if preferred. Fill in the required variables; `OWNER_ID` must be positive. Never reuse another running bot’s token. `IS_TEST_BOT=true` restricts access to the owner and explicitly allowed testers. Set it to `false` to open your own instance to users. If `PUBLIC_BOT_USERNAME` is configured, it must match your public bot username or the app will force test mode. Keep payments disabled.

```bash
docker compose up -d --build
docker compose logs -f bot
```

Redis persists data in `redis_data/`. Never publish this directory, `.env` or backups. For a second instance, use separate container names, data directories and bot tokens. Do not run two polling processes with the same token.

## Architecture

`bot.py` — Telegram handlers, access, referrals, AI generation and polling; `styles.py` — character names, aliases and prompt loading; `characters/` — prompts; `texts.py` — interface strings; `payments.py` — existing payment integration; `test_security.py` — offline checks.

Telegram → aiogram → DeepSeek; Redis stores profiles, entitlements and cache entries. User text is sent to an external AI provider, and generated results are cached for up to one hour. Self-hosters are responsible for privacy, platform compliance, operating costs and data retention. Prompts do not guarantee accurate or safe output; review generated text before sending it.

## Tests and limitations

```bash
python -m pip install -r requirements.txt
python -m unittest -v test_security
```

The included tests mock Redis and HTTP and do not execute real payments. The existing YooKassa module is retained for historical compatibility and disabled in the example configuration. Digital features sold inside Telegram require [Telegram Stars](https://core.telegram.org/bots/payments-stars); Stars are not implemented yet. The retained module is not a recommendation to circumvent platform rules.

## Feedback

Use Issues for bugs and suggestions; report vulnerabilities as described in [SECURITY.md](SECURITY.md). [GT WALKER](https://github.com/GlebTerehov) · [Telegram](https://t.me/GT_Devs).

---
<p align="center"><strong>GT WALKER</strong> · Making digital life simpler.</p>
