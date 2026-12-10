"""Optional payment provider; disabled by default and on every test stand."""
import os
import time
import uuid
import logging
from decimal import Decimal, InvalidOperation
import aiohttp

TARIFFS = {
    "welcome_key": {
        "title": "⚡ СКИДКА 50%: 1 ключ",
        "price": "49.00",
        "desc": "Специальная цена на 1-й ключ (-50% в первые 24ч)"
    },
    "key1": {
        "title": "🔑 1 ключ",
        "price": "99.00",
        "desc": "Открытие любого 1 персонажа навсегда"
    },
    "key3": {
        "title": "🔑 3 ключа (ХИТ)",
        "price": "199.00",
        "desc": "Пакет из 3 ключей для персонажей (выгода 33%)"
    },
    "sub30": {
        "title": "⚡ VIP на 30 дней",
        "price": "299.00",
        "desc": "Полный доступ ко всем стилям на месяц"
    },
    "forever": {
        "title": "👑 Founder VIP Pass",
        "price": "999.00",
        "desc": "Все текущие + ВСЕ будущие персонажи навсегда"
    }
}

def payments_enabled(is_test):
    return (not is_test and os.getenv("PAYMENTS_ENABLED", "false").lower() in ("true", "1", "yes")
            and bool(os.getenv("YOOKASSA_SHOP_ID") and os.getenv("YOOKASSA_SECRET_KEY")))

def valid_payment_id(value):
    try:
        return str(uuid.UUID(value)) == value
    except (ValueError, TypeError, AttributeError):
        return False

def auth():
    return aiohttp.BasicAuth(os.environ["YOOKASSA_SHOP_ID"], os.environ["YOOKASSA_SECRET_KEY"])

async def create_yookassa_payment(user_id, item_key, bot_username, is_test):
    if not payments_enabled(is_test) or item_key not in TARIFFS:
        return "", ""
    tariff = TARIFFS[item_key]
    payload = {"amount": {"value": tariff["price"], "currency": "RUB"},
               "confirmation": {"type": "redirect", "return_url": f"https://t.me/{bot_username}"},
               "capture": True, "description": tariff["title"],
               "metadata": {"user_id": str(user_id), "item_key": item_key}}
    try:
        async with aiohttp.ClientSession(auth=auth()) as session:
            async with session.post("https://api.yookassa.ru/v3/payments", json=payload,
                                    headers={"Idempotence-Key": str(uuid.uuid4())}, timeout=15) as response:
                if response.status in (200, 201):
                    data = await response.json()
                    pid = data.get("id")
                    url = data.get("confirmation", {}).get("confirmation_url", "")
                    if valid_payment_id(pid) and url.startswith("https://"):
                        return pid, url
                logging.warning("[PAYMENT_CREATE] HTTP %s", response.status)
    except Exception as e:
        logging.error("[PAYMENT_CREATE] %s", type(e).__name__)
    return "", ""

async def fetch_yookassa_status(payment_id, is_test):
    if not payments_enabled(is_test) or not valid_payment_id(payment_id):
        return {}
    try:
        async with aiohttp.ClientSession(auth=auth()) as session:
            async with session.get(f"https://api.yookassa.ru/v3/payments/{payment_id}", timeout=10) as response:
                if response.status == 200:
                    return await response.json()
    except Exception as e:
        logging.error("[PAYMENT_FETCH] %s", type(e).__name__)
    return {}

def remember_payment(r, payment_id, user_id, item_key):
    if not valid_payment_id(payment_id) or item_key not in TARIFFS:
        raise ValueError("Invalid payment")
    # Store durable ownership before showing a payment link.
    r.mset({f"payment:{payment_id}:user_id": str(user_id),
            f"payment:{payment_id}:item_key": item_key})

def validate_payment(payment_id, user_id, item_key, data):
    if not valid_payment_id(payment_id) or item_key not in TARIFFS or not isinstance(data, dict):
        return False
    meta, amount = data.get("metadata"), data.get("amount")
    if not isinstance(meta, dict) or not isinstance(amount, dict):
        return False
    if not (data.get("id") == payment_id and data.get("status") == "succeeded" and data.get("paid") is True
            and str(meta.get("user_id")) == str(user_id) and meta.get("item_key") == item_key
            and amount.get("currency") == "RUB"):
        return False
    try:
        paid = Decimal(str(amount.get("value")))
        return paid.is_finite() and paid == Decimal(TARIFFS[item_key]["price"])
    except (InvalidOperation, ValueError):
        return False

# A single MSET commits grant + processed marker. All validation precedes writes.
GRANT_LUA = r"""
local owner = redis.call('GET', KEYS[1])
local tariff = redis.call('GET', KEYS[2])
if (owner and owner ~= ARGV[1]) or (tariff and tariff ~= ARGV[2]) then return 'invalid' end
if (not owner or not tariff) and ARGV[4] ~= 'legacy' then return 'invalid' end
if redis.call('EXISTS', KEYS[3]) == 1 then return 'already' end
local item = ARGV[2]
local writes = {KEYS[3], '1', KEYS[1], ARGV[1], KEYS[2], ARGV[2]}
if item == 'key1' or item == 'key3' or item == 'welcome_key' then
    local raw = redis.call('GET', KEYS[4]) or '0'
    local n = tonumber(raw)
    if not n or n < 0 or n ~= math.floor(n) or n > 9007199254740000 then return 'invalid' end
    table.insert(writes, KEYS[4]); table.insert(writes, string.format('%.0f', n + (item == 'key3' and 3 or 1)))
    if item == 'welcome_key' then table.insert(writes, KEYS[6]); table.insert(writes, '1') end
elseif item == 'sub30' or item == 'forever' then
    local n = tonumber(redis.call('GET', KEYS[5]) or '0')
    if not n or n < 0 or n ~= n or n == math.huge then return 'invalid' end
    local target = math.max(n, 4102444800)
    if item == 'sub30' then target = math.max(n, tonumber(ARGV[3])) + 2592000 end
    table.insert(writes, KEYS[5]); table.insert(writes, tostring(target))
else return 'invalid' end
redis.call('MSET', unpack(writes))
return 'granted'
"""

def grant_payment(r, payment_id, user_id, data, *, allow_legacy=False):
    if not valid_payment_id(payment_id):
        return "invalid", None
    prefix = f"payment:{payment_id}"
    owner = r.get(prefix + ":user_id")
    item = r.get(prefix + ":item_key")
    if owner is not None and owner != str(user_id):
        return "invalid", None
    if (owner is None or item is None) and not allow_legacy:
        return "invalid", None
    if item is None:
        meta = data.get("metadata") if isinstance(data, dict) else None
        item = meta.get("item_key") if isinstance(meta, dict) else None
        if not isinstance(item, str):
            return "invalid", None
    if not validate_payment(payment_id, user_id, item, data):
        return "invalid", None
    keys = [prefix + ":user_id", prefix + ":item_key", prefix + ":processed",
            f"user:{user_id}:keys", f"user:{user_id}:sub_until", f"user:{user_id}:welcome_bought"]
    result = r.eval(GRANT_LUA, len(keys), *keys, str(user_id), item, str(int(time.time())), "legacy" if allow_legacy else "strict")
    return result, item
