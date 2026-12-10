# Security / Безопасность

[English](#english) · [Русский](#русский)

## English

### Reporting vulnerabilities

Please report vulnerabilities privately to the maintainer via [@GT_Devs](https://t.me/GT_Devs). Do not include real tokens, personal user data, or payment identifiers in a public issue. Describe the affected version, impact, and minimal safe reproduction using a test instance.

### Safe deployment

Never commit `.env`, Redis data, backups, tokens, or logs. Use separate tokens and storage for test and production. Run a local secret scan before every publication. The included checks do not guarantee the absence of vulnerabilities. The optional payment module is disabled by default in the example configuration.

## Русский

### Сообщение об уязвимостях

Сообщайте об уязвимостях разработчику в личных сообщениях через [@GT_Devs](https://t.me/GT_Devs). Не публикуйте реальные токены, персональные данные пользователей и идентификаторы платежей в открытых Issues. Укажите затронутую версию, последствия и минимальный безопасный способ воспроизведения на тестовом экземпляре.

### Безопасное развёртывание

Никогда не добавляйте в коммиты `.env`, данные Redis, резервные копии, токены и журналы. Используйте отдельные токены и хранилища для тестовой и рабочей версий. Перед каждой публикацией запускайте локальную проверку на наличие секретов. Включённые в проект проверки не гарантируют отсутствия уязвимостей. Опциональный платёжный модуль отключён по умолчанию в примере конфигурации.
