# Security / Безопасность

Please report vulnerabilities privately to the maintainer via [@GT_Devs](https://t.me/GT_Devs). Do not include real tokens, personal user data, or payment identifiers in a public issue. Describe the affected version, impact and minimal safe reproduction using a test instance.

Never commit `.env`, Redis data, backups, tokens or logs. Use separate tokens and storage for test and production. Run a local secret scan before every publication. The included checks do not guarantee absence of vulnerabilities. The optional payment module is disabled by default in the example configuration.

Сообщайте об уязвимостях лично через [@GT_Devs](https://t.me/GT_Devs), без реальных ключей, данных пользователей и идентификаторов платежей. Не публикуйте их в Issues. Используйте отдельный тестовый экземпляр и проверяйте исходники перед публикацией.
