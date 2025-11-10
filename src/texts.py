"""Bot messages text."""

from .config import settings


def get_start_message() -> str:
    """Welcome message."""
    return f"""⚡ Welcome to {settings.brand_name}!

🚀 **Fast TRX energy rental**

Send {settings.price_trx} TRX → get {settings.energy_amount:,} Energy for {settings.duration} automatically!

💡 **How it works:**
• Send TRX to our payment address  
• We purchase energy via CatFee  
• Energy is delegated to you automatically  
• Done! Your TRON transactions cost less

📋 **Available commands:**  
/address - Deposit address for TRX  
/price - Price and conditions  
/howto - Step-by-step guide  
/account - Account information  
/buy - Create a custom order

⚡ Start now and save on network fees!"""


def get_address_message() -> str:
    """Message containing the deposit address."""
    return f"""💰 **Deposit address for TRX**

`{settings.tron_payment_address}`

📝 **Instructions:**
1. Copy the address above  
2. Send {settings.price_trx} TRX to this address  
3. Energy will be delegated automatically

⏱️ **Processing time:** 1–2 minutes  
⚡ **Energy amount:** {settings.energy_amount:,} Energy  
🕐 **Rental duration:** {settings.duration}

💡 After the deposit, use /account to check your order status."""


def get_price_message() -> str:
    """Message with price and terms."""
    return f"""💎 **Price and terms**

💰 **Cost:** {settings.price_trx} TRX  
⚡ **Energy:** {settings.energy_amount:,} Energy  
🕐 **Duration:** {settings.duration}

📊 **What you get:**  
• Enough energy for ~{settings.energy_amount // 1000} transactions  
• Automatic delegation  
• Save on TRX network fees

🎯 **Minimum amount:** {settings.price_trx} TRX  
⚡ **Maximum energy:** {settings.energy_amount:,} Energy

💡 Use /address to get the deposit address."""


def get_howto_message() -> str:
    """Step-by-step instructions."""
    return f"""📖 **Step-by-step guide**

**Step 1: Get the address**  
• Use the /address command  
• Copy the TRON address

**Step 2: Send TRX**  
• Open your TRON wallet  
• Send {settings.price_trx} TRX to the address  
• Wait for transaction confirmation

**Step 3: Receive energy**  
• Energy is delegated automatically  
• Processing time: 1–2 minutes  
• Amount: {settings.energy_amount:,} Energy  
• Duration: {settings.duration}

**Step 4: Use it**  
• Energy appears in your wallet immediately  
• Use it to pay TRX network fees  
• Save up to 90% on transaction costs

❓ **Having issues?**  
• Double-check the address  
• Make sure you sent {settings.price_trx} TRX  
• Use /account to check the order status

💡 **Tip:** Save your transaction hash so you can track it later."""


def get_buy_success_message(order_data: dict) -> str:
    """Message for successful order creation."""
    order_id = order_data.get('data', {}).get('order_id', 'N/A')
    receiver = order_data.get('data', {}).get('receiver', 'N/A')
    
    return f"""✅ **Order created successfully!**

🆔 **Order ID:** `{order_id}`  
📍 **Receiver:** `{receiver}`  
⚡ **Energy:** {settings.energy_amount:,} Energy  
🕐 **Duration:** {settings.duration}

📊 **Status:** Processing  
⏱️ **Time:** 1–2 minutes

💡 Use /order {order_id} to check the status."""


def get_order_status_message(order_data: dict) -> str:
    """Message displaying the current order status."""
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
    
    return f"""📊 **Order status**

🆔 **ID:** `{order_id}`  
{status_emoji} **Status:** {status.upper()}  
📍 **Receiver:** `{receiver}`  
⚡ **Energy:** {quantity:,} Energy  
🕐 **Duration:** {settings.duration}

💡 **Next steps:**  
• If COMPLETED — energy has been delegated  
• If PROCESSING — please wait 1–2 minutes  
• If FAILED — contact support"""


def get_account_info_message(account_data: dict) -> str:
    """Message showing account information."""
    data = account_data.get('data', {})
    balance = data.get('balance', 0)
    energy_limit = data.get('energy_limit', 0)
    used_energy = data.get('used_energy', 0)
    
    return f"""👤 **Account information**

💰 **Balance:** {balance} TRX  
⚡ **Energy limit:** {energy_limit:,} Energy  
📊 **Used:** {used_energy:,} Energy  
📈 **Available:** {energy_limit - used_energy:,} Energy

💡 **Status:** Active  
🔄 **Last update:** Just now."""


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

**Additional commands:**  
/buy <address> - Create an energy rental order  
/order <ID> - Check order status  
/account - View account information  

**Examples:**  
• `/buy TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE`  
• `/order 12345`

💡 **Need help?** Use /start to begin again."""
