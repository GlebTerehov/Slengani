<p align="center"><img src="assets/banner.ru.svg" alt="Slengani — GT WALKER" width="100%"></p>
<p align="center"><a href="https://github.com/GlebTerehov/Slengani"><img src="assets/lang-en-idle.svg" width="146" alt="English"></a>&nbsp;<a href="https://github.com/GlebTerehov/Slengani/blob/main/README.ru.md"><img src="assets/lang-ru-active.svg" width="146" alt="Русский"></a></p>
<p align="center"><a href="https://t.me/slengani_bot"><img src="assets/slengani-telegram.svg" width="224" alt="Open Slengani in Telegram"></a></p>
<p align="center"><img src="https://img.shields.io/badge/Python-3.11-133e30?logo=python&logoColor=white" alt="Python 3.11"> <img src="https://img.shields.io/badge/aiogram-3-133e30" alt="aiogram 3"> <img src="https://img.shields.io/badge/Redis-7-133e30?logo=redis&logoColor=white" alt="Redis 7"> <img src="https://img.shields.io/badge/Docker-Compose-133e30?logo=docker&logoColor=white" alt="Docker Compose"></p>

# Сленгани — другой характер твоих сообщений

Сленгани — русскоязычный Telegram-бот для стилизации текста с помощью ИИ. Главное отличие — **inline-режим**: не нужно переключаться в отдельный диалог, копировать ответ или вручную пересылать его.

## Как пользоваться

1. Открой [@slengani_bot](https://t.me/slengani_bot), запусти бота и ознакомься с политикой конфиденциальности.
2. В любом чате набери `@slengani_bot царь Я задержусь на десять минут`.
3. Выбери результат в появившемся списке и отправь собеседнику.

> Пример команды; ответ генерируется динамически. Интерфейс и персонажи сейчас русскоязычные, английский README не означает английскую локализацию бота.

## Возможности

- 17 персонажей с отдельными промптами; три базовых стиля доступны без ключей.
- Inline-генерация через DeepSeek, задержка для уменьшения лишних запросов и кеширование результатов в Redis.
- Реферальные ссылки, ключи для открытия персонажей, VIP-доступ и статистика владельца.
- Режим закрытого тестового стенда и отдельная конфигурация развёртывания.
- Опциональный существующий платёжный модуль с проверкой владельца, суммы, валюты и атомарным начислением в Redis.

## Своя установка

Понадобятся Docker с Compose, токен от [BotFather](https://t.me/BotFather), ключ DeepSeek, свой числовой Telegram ID и HTTPS-ссылка на собственную политику конфиденциальности. В BotFather включи inline-режим командой `/setinline`.

```bash
git clone https://github.com/GlebTerehov/Slengani.git
cd Slengani
cp .env.example .env
```

В Windows PowerShell вместо `cp` можно выполнить `Copy-Item .env.example .env`. Заполни обязательные переменные в `.env`; `OWNER_ID` должен быть положительным числом. Не используй токен действующего чужого бота. `IS_TEST_BOT=true` оставляет доступ владельцу и указанным тестировщикам; для собственного публичного экземпляра установи `IS_TEST_BOT=false`. При указании `PUBLIC_BOT_USERNAME` он должен совпадать с username твоего публичного бота, иначе включится тестовый режим. Платежи оставь выключенными.

```bash
docker compose up -d --build
docker compose logs -f bot
```

Redis хранит данные в `redis_data/`. Не публикуй эту папку, `.env` или резервные копии. Для второго экземпляра используй отдельные имена контейнеров, каталог данных и токен. Не запускай два polling-процесса с одним токеном.

## Архитектура

`bot.py` — обработчики Telegram, доступ, рефералы, генерация и polling; `styles.py` — имена, алиасы и загрузка промптов; `characters/` — промпты персонажей; `texts.py` — тексты; `payments.py` — существующая платёжная интеграция; `test_security.py` — автономные проверки.

Telegram → aiogram → DeepSeek; Redis хранит профили, права доступа и кеш. Текст пользователя передаётся внешнему ИИ-провайдеру, а результаты кешируются до часа. Оператор собственного экземпляра отвечает за конфиденциальность, правила платформы, расходы и политику хранения данных. Промпты не гарантируют точность или безопасность ответов; перед отправкой проверяй сгенерированный текст.

## Проверки и ограничения

```bash
python -m pip install -r requirements.txt
python -m unittest -v test_security
```

Тесты используют имитацию Redis и HTTP, не проводят реальные платежи. В проекте сохранён существующий модуль ЮKassa для исторической совместимости, отключённый в примере конфигурации. Для цифровых функций внутри Telegram требуется [Telegram Stars](https://core.telegram.org/bots/payments-stars); Stars пока не реализованы. Платёжный модуль не является рекомендацией по обходу правил платформы.

## Обратная связь

Сообщения об ошибках и идеи — через Issues; уязвимости — по инструкции в [SECURITY.md](SECURITY.md). [GT WALKER](https://github.com/GlebTerehov) · [Telegram](https://t.me/GT_Devs).

---
<p align="center"><strong>GT WALKER</strong> · Making digital life simpler.</p>
