import os

SUPPORT_URL = os.getenv("SUPPORT_URL", "").strip()

# Тексты на кнопках
BTN_REF = "👥 Реферальная программа"
BTN_STYLES = "🎭 Персонажи"
BTN_BUY = "🔓 Открыть персонажей"
BTN_SUPPORT = "🆘 Поддержка"
BTN_BACK = "⬅️ Назад в меню"
BTN_WRITE_ADMIN = "✍️ Написать админу"
BTN_UNLOCK_KEY = "🔓 Открыть персонажа за 1 ключ"

# Тексты сообщений
def get_main_menu_text(bot_username: str, access_text: str, keys_count: int) -> str:
    return (
        f"🤖 *Главное меню бота Сленгани\\!*\n\n"
        f"Я превращаю обычный текст в мемные шедевры прямо на лету в любых чатах\\.\n\n"
        f"🔥 *Твой статус:* {access_text}\n"
        f"🔑 *Доступные ключи:* {keys_count} шт\\.\n\n"
        f"💡 *Как пользоваться:* Перейди в нужный чат, начни писать в поле ввода: `@{bot_username} ленин твой текст` и кликни на всплывающее окно\\!"
    )

def get_ref_text(ref_link: str, refs_count: int) -> str:
    return (
        f"👥 *Реферальная программа*\n\n"
        f"Приглашай своих друзей и знакомых по реферальной ссылке ниже\\. За каждого активировавшего бота друга ты моментально получаешь *\\+1 Ключ* на баланс навсегда\\!\n\n"
        f"📊 *Твоя статистика:* Приглашено друзей: *{refs_count}* чел\\.\n\n"
        f"🔗 *Твоя реферальная ссылка:* \n`{ref_link}`"
    )

TEXT_SUPPORT = (
    "🆘 *Поддержка пользователей*\n\n"
    "Здесь вы можете предложить свою креативную идею для улучшения нашего бота, разобраться с тонкостями функционала и оперативно решить любую возникшую проблему\\."
)

def get_buy_text(keys_count: int) -> str:
    return (
        f"💳 *Пополнение баланса и подписка*\n\n"
        f"🔑 *Твой баланс:* {keys_count} ключей\n\n"
        f"🛒 *Прайс\\-лист проекта:*\n"
        f"• Покупка 1 ключа \\(открывает 1 персонажа навсегда\\) — *99 руб*\\.\n"
        f"• Full VIP\\-подписка \\(все персонажи открыты, пока оплачена\\) — *299 руб/мес*\\.\n\n"
        f"⚙️ В данный момент платежный шлюз настраивается\\. Проверьте доступность покупок позднее\\."
    )

def get_styles_menu_text(unlocked_list: list, locked_list: list) -> str:
    unlocked_text = "\n".join(unlocked_list) if unlocked_list else "• Нет доступных"
    locked_text = "\n".join(locked_list) if locked_list else "• Все персонажи открыты\\!"
    return (
        f"🎭 *Список ИИ\\-персонажей*\n\n"
        f"🔓 *РАЗБЛОКИРОВАННЫЕ \\(Безлимит\\):*\n{unlocked_text}\n\n"
        f"🔒 *ЗАКРЫТЫЕ \\(Требуется ключ\\):*\n{locked_text}"
    )

def get_viral_tail(style_input: str, bot_username: str, user_id: int) -> str:
    return (
        f"\n\n— — — — — — — — — — — —\n"
        f"✍️ Текст сленганут в стиле {style_input.upper()} через @{bot_username}\n"
        f"🔥 Открывай новых ИИ-персонажей бесплатно по ссылке: t.me/{bot_username}?start={user_id}"
    )

def get_no_access_inline_text(style_input: str, bot_username: str) -> str:
    return f"Персонаж *{style_input.upper()}* закрыт. Открыть его можно в меню бота: t.me/{bot_username}"
