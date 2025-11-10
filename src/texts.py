"""Bot messages text."""

from .config import settings


def get_start_message() -> str:
    """Welcome message."""
    return f"""⚡ Welcome to {settings.brand_name}!

🚀 **Fast TRX energy rental**

Send {settings.price_trx} TRX → get {settings.energy_amount:,} Energy for {settings.duration} automatically!

💡 **How it works:**
• Send TRX to our payment address `{settings.tron_payment_address}`
• We purchase energy from stakers  
• Energy is delegated to you (payer address)
• Done! Your TRON transactions cost ~80% less

📋 **Quick Tips:**  
• Don't send from the exchanges, energy will be delegated to the address, from which the TRX was sent
• If transaction without rental requires 14 TRX to be burn, the you will need ~{settings.energy_amount:,} i.e. send {settings.price_trx} TRX
• If transaction without rental requires 28 TRX to be burn, the you will need ~{settings.energy_amount * 2:,} i.e. send {settings.price_trx * 2} TRX
• You can rent up to {settings.energy_amount * 100:,} energy at a time
• The payment amount must be a multiple of {settings.price_trx}

⚡ Start now and save up to 90% on network fees!"""


def get_address_message() -> str:
    """Message containing the deposit address."""
    return f"""💰 **Deposit address for TRX**

`{settings.tron_payment_address}`

📝 **Instructions:**
1. Copy the address above  
2. Send at least {settings.price_trx} TRX to this address  
3. Energy will be delegated automatically

⏱️ **Processing time:** ~10-15 seconds 
⚡ **Energy amount:** {settings.energy_amount:,} Energy  
🕐 **Rental duration:** {settings.duration}

💡 After the deposit, energy will be delegated automatically."""


def get_price_message() -> str:
    """Message with price and terms."""
    return f"""💎 **Price and terms**

💰 **Cost:** {settings.price_trx} TRX  
⚡ **Energy:** {settings.energy_amount:,} Energy  
🕐 **Duration:** {settings.duration}

📊 **What you get:**  
• Enough energy for 1 USDT transactions, in case receiver already hold USDT. If not, 130K energy will be required i.e. {settings.price_trx * 2} TRX
• Automatic delegation  
• Save up to 90% on TRX network fees

🎯 **Minimum amount:** {settings.price_trx} TRX  
⚡ **Maximum energy:** {settings.energy_amount * 100:,} Energy

💡 Use ⚡ **Quick Rental** to get the deposit address."""


def get_howto_message() -> str:
    """Step-by-step instructions."""
    return f"""📖 **Step-by-step guide**

**Step 1: Get the address**  
• Use the ⚡ **Quick Rental** commbuttonand  
• Copy the TRON address

**Step 2: Send TRX**  
• Open your TRON wallet  
• Send {settings.price_trx} TRX to the address  
• Wait for transaction confirmation

**Step 3: Receive energy**  
• Energy is delegated automatically  
• Processing time: ~10-15 seconds  
• Amount: {settings.energy_amount:,} Energy  
• Duration: {settings.duration}

**Step 4: Use it**  
• Energy appears in your wallet immediately  
• Use it to pay TRX network fees  
• Save up to 90% on transaction costs

❓ **Having issues?**  
• Double-check the address  
• Make sure you sent {settings.price_trx} TRX  
• Save your transaction hash to track it later
• Contact me

💡 **Tip:** Save your transaction hash so you can track it later."""


def get_error_message(error: str) -> str:
    """Message for generic errors."""
    return f"""❌ **An error occurred**

{error}

💡 **What to do:**  
• Check whether the command is correct  
• Verify all parameters  
• Try again in one minute

🆘 **Need help?** Contact support."""


def get_invalid_address_message() -> str:
    """Message for invalid TRON address."""
    return """❌ **Invalid TRON address**

A valid TRON address must:  
• Start with 'T'  
• Contain 34 characters  
• Use the correct Base58 format

💡 **Example of a valid address:**  
`TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE`

🔄 Try again with a valid address."""


def get_help_message() -> str:
    """Help message listing all commands."""
    return f"""📋 **Available commands**

**Main commands:**  
/start - Start using the bot  
/address - Get deposit address for TRX  
/price - View price and conditions  
/howto - Detailed step-by-step guide  

💡 **Need help?** Use /start to begin again."""
