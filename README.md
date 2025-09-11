# TRX Energy Subleasing Bot

Telegram-бот для саблизинга энергии TRX через CatFee API. Позволяет пользователям легко покупать энергию TRX для снижения комиссий за транзакции.

## 🚀 Возможности

- **Простая покупка энергии**: Отправь TRX → получи энергию автоматически
- **Интеграция с CatFee**: Надежная покупка через официальный API
- **Валидация адресов**: Проверка корректности TRON-адресов
- **Отслеживание ордеров**: Проверка статуса покупки энергии
- **Информация об аккаунте**: Баланс и лимиты CatFee

## 📋 Команды бота

### Основные команды
- `/start` - Начать работу с ботом
- `/address` - Получить адрес для депозита TRX
- `/price` - Узнать цену и условия
- `/howto` - Подробная инструкция

### Дополнительные команды
- `/buy <адрес>` - Создать ордер на покупку энергии
- `/order <ID>` - Проверить статус ордера
- `/account` - Информация об аккаунте CatFee

## 🛠 Быстрый старт

### 1. Клонирование и установка

```bash
git clone <repository-url>
cd trx-energy-subleasing-bot
pip install -r requirements.txt
```

### 2. Настройка окружения

Скопируйте файл конфигурации:
```bash
cp env.example .env
```

Отредактируйте `.env` файл:
```env
# Telegram
BOT_TOKEN=your_bot_token_here

# Платёжный адрес (куда пользователи шлют TRX)
TRON_PAYMENT_ADDRESS=your_tron_address_here

# CatFee
CATFEE_BASE_URL=https://api.catfee.io
CATFEE_API_KEY=your_api_key_here
CATFEE_API_SECRET=your_api_secret_here

# Бизнес-настройки
PRICE_TRX=5
ENERGY_AMOUNT=65000
DURATION=1h
BRAND_NAME=YourBrand
```

### 3. Запуск

```bash
python -m src.bot
```

Или используйте Makefile:
```bash
make install
make run
```

## 🐳 Docker

### Сборка образа
```bash
make docker-build
```

### Запуск в Docker
```bash
make docker-run
```

### Просмотр логов
```bash
make docker-logs
```

## 🧪 Тестирование

Запуск тестов:
```bash
make test
```

Или напрямую:
```bash
pytest tests/ -v
```

## 🔧 Разработка

### Структура проекта
```
trx-energy-subleasing-bot/
├── README.md
├── env.example
├── requirements.txt
├── Dockerfile
├── Makefile
├── pyproject.toml
└── src/
    ├── __init__.py
    ├── bot.py              # Основная логика бота
    ├── config.py           # Конфигурация
    ├── texts.py            # Тексты сообщений
    ├── validators.py       # Валидаторы
    └── catfee_client.py    # Клиент CatFee API
tests/
    ├── __init__.py
    ├── test_validators.py
    └── test_catfee_signing.py
```

### Линтинг
```bash
make lint
```

### Очистка
```bash
make clean
```

## 🔐 Безопасность

- **Никогда не логируйте** `CATFEE_API_SECRET`
- Храните все ключи в переменных окружения
- Используйте IP allow-list для CatFee API
- Регулярно обновляйте зависимости

## 🌐 Переключение на тестовую среду

Для тестирования используйте тестовую среду CatFee:

```env
CATFEE_BASE_URL=https://nile.catfee.io
```

## 🚨 Troubleshooting

### Частые ошибки

**1. Неверная подпись CatFee API**
- Проверьте правильность `CATFEE_API_SECRET`
- Убедитесь, что timestamp генерируется в UTC
- Проверьте формат `requestPath`

**2. Пустой API ключ**
- Убедитесь, что переменные окружения загружены
- Проверьте файл `.env`

**3. Неверный TRON-адрес**
- Адрес должен начинаться с 'T'
- Длина должна быть 34 символа
- Используйте только Base58Check символы

**4. Ошибки HTTP**
- Проверьте доступность CatFee API
- Убедитесь в правильности `CATFEE_BASE_URL`

### Логи

Бот выводит подробные логи в консоль. Уровень логирования: `INFO`.

## 📊 Мониторинг

- Следите за логами бота
- Проверяйте статус ордеров через `/order`
- Мониторьте баланс через `/account`

## 🤝 Вклад в проект

1. Форкните репозиторий
2. Создайте ветку для новой функции
3. Внесите изменения
4. Добавьте тесты
5. Создайте Pull Request

## 📄 Лицензия

MIT License

## 🆘 Поддержка

При возникновении проблем:
1. Проверьте логи бота
2. Убедитесь в правильности конфигурации
3. Проверьте статус CatFee API
4. Создайте issue в репозитории

---

**Важно**: Этот бот предназначен для образовательных целей. Убедитесь, что соблюдаете все применимые законы и правила при использовании.
# TRX-Enegry-Sublease-TG-Bot
