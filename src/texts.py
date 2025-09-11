"""Тексты сообщений бота."""

from .config import settings


def get_start_message() -> str:
    """Приветственное сообщение."""
    return f"""⚡ Добро пожаловать в {settings.brand_name}!

🚀 **Быстрое получение энергии TRX**

Отправь {settings.price_trx} TRX → получи {settings.energy_amount:,} Energy на {settings.duration} автоматически!

💡 **Как это работает:**
• Ты отправляешь TRX на наш адрес
• Мы покупаем энергию через CatFee
• Энергия автоматически делегируется тебе
• Готово! Твои транзакции теперь дешевле

📋 **Доступные команды:**
/address - Адрес для депозита TRX
/price - Цена и условия
/howto - Подробная инструкция

⚡ Начни прямо сейчас!"""


def get_address_message() -> str:
    """Сообщение с адресом для депозита."""
    return f"""💰 **Адрес для депозита TRX**

```
{settings.tron_payment_address}
```

📝 **Инструкция:**
1. Скопируй адрес выше
2. Отправь {settings.price_trx} TRX на этот адрес
3. Энергия будет автоматически делегирована тебе

⏱️ **Время обработки:** 1-2 минуты
⚡ **Количество энергии:** {settings.energy_amount:,} Energy
🕐 **Срок аренды:** {settings.duration}

💡 После депозита используй /account для проверки статуса"""


def get_price_message() -> str:
    """Сообщение с ценой и условиями."""
    return f"""💎 **Цена и условия**

💰 **Стоимость:** {settings.price_trx} TRX
⚡ **Энергия:** {settings.energy_amount:,} Energy
🕐 **Срок аренды:** {settings.duration}

📊 **Что ты получаешь:**
• Достаточно энергии для ~{settings.energy_amount // 1000} транзакций
• Автоматическое делегирование
• Экономия на комиссиях TRX

🎯 **Минимальная сумма:** {settings.price_trx} TRX
⚡ **Максимальная энергия:** {settings.energy_amount:,} Energy

💡 Используй /address для получения адреса депозита"""


def get_howto_message() -> str:
    """Подробная инструкция."""
    return f"""📖 **Пошаговая инструкция**

**Шаг 1: Получение адреса**
• Используй команду /address
• Скопируй TRON-адрес

**Шаг 2: Отправка TRX**
• Открой свой TRON-кошелек
• Отправь {settings.price_trx} TRX на указанный адрес
• Дождись подтверждения транзакции

**Шаг 3: Получение энергии**
• Энергия автоматически делегируется тебе
• Время обработки: 1-2 минуты
• Количество: {settings.energy_amount:,} Energy
• Срок: {settings.duration}

**Шаг 4: Использование**
• Энергия сразу доступна в твоем кошельке
• Используй для оплаты комиссий TRX
• Экономия до 90% на комиссиях

❓ **Проблемы?**
• Проверь правильность адреса
• Убедись, что отправил {settings.price_trx} TRX
• Используй /account для проверки статуса

💡 **Совет:** Сохрани хеш транзакции для отслеживания"""


def get_buy_success_message(order_data: dict) -> str:
    """Сообщение об успешном создании ордера."""
    order_id = order_data.get('data', {}).get('order_id', 'N/A')
    receiver = order_data.get('data', {}).get('receiver', 'N/A')
    
    return f"""✅ **Ордер создан успешно!**

🆔 **ID ордера:** `{order_id}`
📍 **Получатель:** `{receiver}`
⚡ **Энергия:** {settings.energy_amount:,} Energy
🕐 **Срок:** {settings.duration}

📊 **Статус:** Обрабатывается
⏱️ **Время:** 1-2 минуты

💡 Используй /order {order_id} для проверки статуса"""


def get_order_status_message(order_data: dict) -> str:
    """Сообщение со статусом ордера."""
    data = order_data.get('data', {})
    order_id = data.get('order_id', 'N/A')
    status = data.get('status', 'Unknown')
    receiver = data.get('receiver', 'N/A')
    quantity = data.get('quantity', settings.energy_amount)
    
    status_emoji = {
        'pending': '⏳',
        'processing': '🔄',
        'completed': '✅',
        'failed': '❌',
        'cancelled': '🚫'
    }.get(status.lower(), '❓')
    
    return f"""📊 **Статус ордера**

🆔 **ID:** `{order_id}`
{status_emoji} **Статус:** {status.upper()}
📍 **Получатель:** `{receiver}`
⚡ **Энергия:** {quantity:,} Energy
🕐 **Срок:** {settings.duration}

💡 **Что дальше:**
• При статусе COMPLETED - энергия уже у тебя
• При статусе PROCESSING - жди 1-2 минуты
• При статусе FAILED - обратись в поддержку"""


def get_account_info_message(account_data: dict) -> str:
    """Сообщение с информацией об аккаунте."""
    data = account_data.get('data', {})
    balance = data.get('balance', 0)
    energy_limit = data.get('energy_limit', 0)
    used_energy = data.get('used_energy', 0)
    
    return f"""👤 **Информация об аккаунте**

💰 **Баланс:** {balance} TRX
⚡ **Лимит энергии:** {energy_limit:,} Energy
📊 **Использовано:** {used_energy:,} Energy
📈 **Доступно:** {energy_limit - used_energy:,} Energy

💡 **Статус:** Активен
🔄 **Последнее обновление:** Только что"""


def get_error_message(error: str) -> str:
    """Сообщение об ошибке."""
    return f"""❌ **Произошла ошибка**

{error}

💡 **Что делать:**
• Проверь правильность команды
• Убедись, что все параметры корректны
• Попробуй еще раз через минуту

🆘 **Нужна помощь?** Обратись в поддержку"""


def get_invalid_address_message() -> str:
    """Сообщение о невалидном адресе."""
    return """❌ **Неверный TRON-адрес**

TRON-адрес должен:
• Начинаться с 'T'
• Содержать 34 символа
• Использовать правильный формат

💡 **Пример правильного адреса:**
`TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE`

🔄 Попробуй еще раз с корректным адресом"""


def get_help_message() -> str:
    """Справка по командам."""
    return f"""📋 **Доступные команды**

**Основные команды:**
/start - Начать работу с ботом
/address - Получить адрес для депозита TRX
/price - Узнать цену и условия
/howto - Подробная инструкция

**Дополнительные команды:**
/buy <адрес> - Создать ордер на покупку энергии
/order <ID> - Проверить статус ордера
/account - Информация об аккаунте

**Примеры использования:**
• `/buy TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE`
• `/order 12345`

💡 **Нужна помощь?** Используй /start для начала"""
