# TRX Energy Subleasing Bot

Telegram bot that subleases TRX energy through the CatFee API. Users can instantly rent energy to reduce on-chain fees, while CatFee handles order execution.

## 🚀 Features

- **Quick energy rental** – send TRX and receive energy automatically.
- **CatFee integration** – signed requests against the official CatFee REST API.
- **Smart validation** – TRON addresses validated before order creation.
- **Order tracking** – fetch CatFee order status from the bot.
- **Account insights** – view CatFee balance, limit, and usage.
- **Reply keyboard UX** – custom keyboard shortcuts for core actions.

## 🎛️ Reply Keyboard Layout

```
⚡ Quick Rental      👤 Profile      📝 Custom Rental

💰 Price             💬 About
```

- **⚡ Quick Rental** → `/address`
- **👤 Profile** → `/account`
- **📝 Custom Rental** → `/buy`
- **💰 Price** → `/price`
- **💬 About** → `/howto`

The keyboard appears on `/start` and `/help`, and you can still type commands manually.

## 📋 Bot Commands

### Core commands
- `/start` – show welcome message and keyboard
- `/address` – get the TRON deposit address
- `/price` – see energy pricing and terms
- `/howto` – step-by-step instructions
- `/account` – CatFee balance and energy stats

### Additional commands
- `/buy <TRON_ADDRESS>` – create a custom rental order
- `/order <ORDER_ID>` – check an existing order status
- `/help` – list commands and show keyboard again

## 🛠️ Quick Start

### 1. Clone and install

```bash
git clone https://github.com/ironwithiniv/TRX-Enegry-Sublease-TG-Bot.git
cd TRX-Enegry-Sublease-TG-Bot
pip install -r requirements.txt
```

### 2. Configure environment variables

Copy the example file and adjust it:

```bash
cp env.example .env
```

Edit `.env`:

```env
# Telegram
BOT_TOKEN=your_bot_token_here

# TRX payment address (users send TRX here)
TRON_PAYMENT_ADDRESS=your_tron_address_here

# CatFee
CATFEE_BASE_URL=https://api.catfee.io
CATFEE_API_KEY=your_api_key_here
CATFEE_API_SECRET=your_api_secret_here

# Business rules
PRICE_TRX=5
ENERGY_AMOUNT=65000
DURATION=1h
BRAND_NAME=YourBrand
```

### 3. Run the bot

```bash
python -m src.bot
```

or via Makefile:

```bash
make install
make run
```

## 🐳 Docker

Build the image:

```bash
make docker-build
```

Run the container:

```bash
make docker-run
```

Follow logs:

```bash
make docker-logs
```

## 🧪 Testing

```bash
make test
```

or

```bash
pytest tests/ -v
```

## 🔧 Project Structure

```
TRX-Enegry-Sublease-TG-Bot/
├── Dockerfile
├── Makefile
├── README.md
├── env.example
├── pyproject.toml
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── bot.py             # Telegram handlers, reply keyboard wiring
│   ├── catfee_client.py   # CatFee REST client and signing
│   ├── config.py          # Pydantic settings loader
│   ├── keyboards.py       # Reply keyboard definitions
│   ├── texts.py           # All user-facing copy
│   └── validators.py      # TRON address utilities
└── tests/
    ├── __init__.py
    ├── test_catfee_signing.py
    └── test_validators.py
```

Useful Make targets:

```bash
make lint     # run configured linters (ruff, etc. if installed)
make clean    # remove caches and build artifacts
```

## 🔐 Security Tips

- **Never log** `CATFEE_API_SECRET` or other secrets.
- Keep API keys in environment variables only.
- Use CatFee IP allow lists and rotate keys regularly.
- Apply dependency updates frequently (watch `requirements.txt`).

## 🌐 Testing Against Nile (Testnet)

Switch the CatFee base URL to Nile when experimenting:

```env
CATFEE_BASE_URL=https://nile.catfee.io
```

## 🚨 Troubleshooting

| Issue | Checklist |
|-------|-----------|
| Invalid CatFee signature | Confirm `CATFEE_API_SECRET`, ensure timestamp is UTC, verify request path |
| Empty API key/secret | Confirm `.env` is loaded, double-check environment variables |
| Invalid TRON address | Must start with `T`, be 34 chars, use Base58 alphabet |
| HTTP errors | Confirm CatFee API is reachable and URL is correct |

Logs are written to stdout at `INFO` level. Use Docker logs or your process manager to inspect them.

## 📊 Monitoring

- Watch runtime logs for errors.
- Use `/order <id>` within Telegram to monitor order progress.
- Check `/account` periodically to ensure enough balance and energy limit remain.

## 🤝 Contributing

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Add or update tests.
5. Open a pull request.

## 📄 License

MIT License.

## 🆘 Support

If you get stuck:

1. Check the logs (local or Docker).
2. Verify your `.env` configuration.
3. Confirm CatFee API status.
4. Open an issue on GitHub.

---

**Disclaimer:** This bot is provided for educational purposes. Ensure your usage complies with all applicable laws and CatFee terms of service.
