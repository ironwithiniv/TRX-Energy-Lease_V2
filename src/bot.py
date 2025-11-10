"""Core Telegram bot logic for TRX energy subleasing."""

import logging
import sys
from typing import Optional

from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from .config import settings
from .keyboards import main_keyboard
from .texts import (
    get_address_message,
    get_error_message,
    get_help_message,
    get_howto_message,
    get_price_message,
    get_start_message,
    get_tips_message,
)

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


@router.message(F.text == "⚡ Quick Rental")
async def quick_rental_handler(message: Message) -> None:
    """Show the deposit address when the user taps Quick Rental."""
    await address_command(message)


@router.message(F.text == "💰 Price")
async def price_handler(message: Message) -> None:
    """Show pricing information when the user taps Price."""
    await price_command(message)


@router.message(F.text == "💡 Tips")
async def tips_handler(message: Message) -> None:
    """Show quick tips when the user taps Tips."""
    try:
        await message.answer(
            get_tips_message(),
            parse_mode='Markdown',
        )
    except Exception as e:
        logger.error(f"Error in tips handler: {e}")
        await message.answer(get_error_message("Error while showing tips"))


@router.message(F.text == "💬 About")
async def about_handler(message: Message) -> None:
    """Show the how-it-works guide when the user taps About."""
    await howto_command(message)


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
