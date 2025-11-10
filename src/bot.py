"""Core Telegram bot logic for TRX energy subleasing."""

import logging
import sys
from typing import Optional

from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from .catfee_client import CatFeeAPIError, catfee_client
from .config import settings
from .keyboards import main_keyboard
from .texts import (
    get_account_info_message,
    get_address_message,
    get_buy_success_message,
    get_error_message,
    get_help_message,
    get_howto_message,
    get_invalid_address_message,
    get_order_status_message,
    get_price_message,
    get_start_message,
)
from .validators import is_valid_tron_address

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create router instance
router = Router()


@router.message(CommandStart())
async def start_command(message: Message) -> None:
    """Handle /start command."""
    try:
        await message.answer(
            get_start_message(),
            parse_mode='Markdown',
            reply_markup=main_keyboard,
        )
    except Exception as e:
        logger.error(f"Error in start command: {e}")
        await message.answer(get_error_message("Error while launching the bot"))


@router.message(Command("address"))
async def address_command(message: Message) -> None:
    """Handle /address command."""
    try:
        await message.answer(
            get_address_message(),
            parse_mode='Markdown'
        )
    except Exception as e:
        logger.error(f"Error in address command: {e}")
        await message.answer(get_error_message("Error while retrieving the deposit address"))


@router.message(Command("price"))
async def price_command(message: Message) -> None:
    """Handle /price command."""
    try:
        await message.answer(
            get_price_message(),
            parse_mode='Markdown'
        )
    except Exception as e:
        logger.error(f"Error in price command: {e}")
        await message.answer(get_error_message("Error while retrieving the pricing information"))


@router.message(Command("howto"))
async def howto_command(message: Message) -> None:
    """Handle /howto command."""
    try:
        await message.answer(
            get_howto_message(),
            parse_mode='Markdown'
        )
    except Exception as e:
        logger.error(f"Error in howto command: {e}")
        await message.answer(get_error_message("Error while retrieving the instructions"))


@router.message(Command("help"))
async def help_command(message: Message) -> None:
    """Handle /help command."""
    try:
        await message.answer(
            get_help_message(),
            parse_mode='Markdown',
            reply_markup=main_keyboard,
        )
    except Exception as e:
        logger.error(f"Error in help command: {e}")
        await message.answer(get_error_message("Error while retrieving the help information"))


@router.message(Command("buy"))
async def buy_command(message: Message) -> None:
    """Handle /buy <TRON_ADDRESS> command."""
    try:
        # Extract the TRON address from the command
        command_parts = message.text.split()
        if len(command_parts) < 2:
            await message.answer(
                "❌ **Invalid command format**\n\n"
                "Use: `/buy <TRON_ADDRESS>`\n"
                "Example: `/buy TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE`",
                parse_mode='Markdown'
            )
            return
        
        tron_address = command_parts[1].strip()
        
        # Validate the TRON address
        if not is_valid_tron_address(tron_address):
            await message.answer(get_invalid_address_message(), parse_mode='Markdown')
            return
        
        # Create the order
        try:
            order_data = catfee_client.create_order(
                receiver=tron_address,
                quantity=settings.energy_amount,
                duration=settings.duration,
                activate=True
            )
            
            await message.answer(
                get_buy_success_message(order_data),
                parse_mode='Markdown'
            )
            
        except CatFeeAPIError as e:
            logger.error(f"CatFee API error in buy command: {e}")
            await message.answer(
                get_error_message(f"CatFee API error: {e}"),
                parse_mode='Markdown'
            )
            
    except Exception as e:
        logger.error(f"Error in buy command: {e}")
        await message.answer(get_error_message("Error while creating the order"))


@router.message(Command("order"))
async def order_command(message: Message) -> None:
    """Handle /order <ORDER_ID> command."""
    try:
        # Extract the order ID from the command
        command_parts = message.text.split()
        if len(command_parts) < 2:
            await message.answer(
                "❌ **Invalid command format**\n\n"
                "Use: `/order <ORDER_ID>`\n"
                "Example: `/order 12345`",
                parse_mode='Markdown'
            )
            return
        
        order_id = command_parts[1].strip()
        
        # Retrieve order information
        try:
            order_data = catfee_client.get_order(order_id)
            
            await message.answer(
                get_order_status_message(order_data),
                parse_mode='Markdown'
            )
            
        except CatFeeAPIError as e:
            logger.error(f"CatFee API error in order command: {e}")
            await message.answer(
                get_error_message(f"CatFee API error: {e}"),
                parse_mode='Markdown'
            )
            
    except Exception as e:
        logger.error(f"Error in order command: {e}")
        await message.answer(get_error_message("Error while fetching the order status"))


@router.message(Command("account"))
async def account_command(message: Message) -> None:
    """Handle /account command."""
    try:
        # Retrieve account information
        try:
            account_data = catfee_client.get_account()
            
            await message.answer(
                get_account_info_message(account_data),
                parse_mode='Markdown'
            )
            
        except CatFeeAPIError as e:
            logger.error(f"CatFee API error in account command: {e}")
            await message.answer(
                get_error_message(f"CatFee API error: {e}"),
                parse_mode='Markdown'
            )
            
    except Exception as e:
        logger.error(f"Error in account command: {e}")
        await message.answer(get_error_message("Error while retrieving account information"))


@router.message(F.text == "⚡ Quick Rental")
async def quick_rental_handler(message: Message) -> None:
    """Show the deposit address when the user taps Quick Rental."""
    await address_command(message)


@router.message(F.text == "👤 Profile")
async def profile_handler(message: Message) -> None:
    """Show account information when the user taps Profile."""
    await account_command(message)


@router.message(F.text == "📝 Custom Rental")
async def custom_rental_handler(message: Message) -> None:
    """Prompt the user to enter the TRON address for a custom rental."""
    await message.answer(
        "✏️ Please enter the TRON address you want to rent energy for.\n"
        "Example:\n"
        "`/buy TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE`",
        parse_mode='Markdown'
    )


@router.message(F.text == "💰 Price")
async def price_handler(message: Message) -> None:
    """Show pricing information when the user taps Price."""
    await price_command(message)


@router.message(F.text == "💬 About")
async def about_handler(message: Message) -> None:
    """Show the how-it-works guide when the user taps About."""
    await howto_command(message)


@router.message(F.text)
async def handle_text(message: Message) -> None:
    """Handle free-form text messages."""
    # If the message looks like a TRON address, suggest creating an order
    text = message.text.strip()
    if is_valid_tron_address(text):
        await message.answer(
            f"💡 **Detected a TRON address!**\n\n"
            f"Address: `{text}`\n\n"
            f"Would you like to create an energy rental order?\n"
            f"Use the command: `/buy {text}`",
            parse_mode='Markdown'
        )
    else:
        await message.answer(
            "❓ **I did not understand the command**\n\n"
            "Use /start to begin or /help for assistance",
            parse_mode='Markdown'
        )


async def main() -> None:
    """Entry point that starts the bot."""
    try:
        # Create bot and dispatcher
        bot = Bot(token=settings.bot_token)
        dp = Dispatcher()
        
        # Register router
        dp.include_router(router)
        
        # Start polling
        logger.info("Starting bot...")
        await dp.start_polling(bot)
        
    except Exception as e:
        logger.error(f"Error starting bot: {e}")
        sys.exit(1)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
