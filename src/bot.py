"""Основная логика Telegram-бота для саблизинга энергии TRX."""

import logging
import sys
from typing import Optional

from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from aiogram.utils.markdown import code, hbold

from .catfee_client import CatFeeAPIError, catfee_client
from .config import settings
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
from .validators import is_valid_tron_address, validate_tron_address

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Создание роутера
router = Router()


@router.message(CommandStart())
async def start_command(message: Message) -> None:
    """Обработчик команды /start."""
    try:
        await message.answer(
            get_start_message(),
            parse_mode='Markdown'
        )
    except Exception as e:
        logger.error(f"Error in start command: {e}")
        await message.answer(get_error_message("Ошибка при запуске бота"))


@router.message(Command("address"))
async def address_command(message: Message) -> None:
    """Обработчик команды /address."""
    try:
        await message.answer(
            get_address_message(),
            parse_mode='Markdown'
        )
    except Exception as e:
        logger.error(f"Error in address command: {e}")
        await message.answer(get_error_message("Ошибка при получении адреса"))


@router.message(Command("price"))
async def price_command(message: Message) -> None:
    """Обработчик команды /price."""
    try:
        await message.answer(
            get_price_message(),
            parse_mode='Markdown'
        )
    except Exception as e:
        logger.error(f"Error in price command: {e}")
        await message.answer(get_error_message("Ошибка при получении цены"))


@router.message(Command("howto"))
async def howto_command(message: Message) -> None:
    """Обработчик команды /howto."""
    try:
        await message.answer(
            get_howto_message(),
            parse_mode='Markdown'
        )
    except Exception as e:
        logger.error(f"Error in howto command: {e}")
        await message.answer(get_error_message("Ошибка при получении инструкции"))


@router.message(Command("help"))
async def help_command(message: Message) -> None:
    """Обработчик команды /help."""
    try:
        await message.answer(
            get_help_message(),
            parse_mode='Markdown'
        )
    except Exception as e:
        logger.error(f"Error in help command: {e}")
        await message.answer(get_error_message("Ошибка при получении справки"))


@router.message(Command("buy"))
async def buy_command(message: Message) -> None:
    """Обработчик команды /buy <TRON_ADDRESS>."""
    try:
        # Извлекаем адрес из команды
        command_parts = message.text.split()
        if len(command_parts) < 2:
            await message.answer(
                "❌ **Неверный формат команды**\n\n"
                "Используй: `/buy <TRON_ADDRESS>`\n"
                "Пример: `/buy TQn9Y2khEsLJW1ChVWFMSMeRDow5KcbLSE`",
                parse_mode='Markdown'
            )
            return
        
        tron_address = command_parts[1].strip()
        
        # Валидация адреса
        if not is_valid_tron_address(tron_address):
            await message.answer(get_invalid_address_message(), parse_mode='Markdown')
            return
        
        # Создание ордера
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
                get_error_message(f"Ошибка CatFee API: {e}"),
                parse_mode='Markdown'
            )
            
    except Exception as e:
        logger.error(f"Error in buy command: {e}")
        await message.answer(get_error_message("Ошибка при создании ордера"))


@router.message(Command("order"))
async def order_command(message: Message) -> None:
    """Обработчик команды /order <ORDER_ID>."""
    try:
        # Извлекаем ID ордера из команды
        command_parts = message.text.split()
        if len(command_parts) < 2:
            await message.answer(
                "❌ **Неверный формат команды**\n\n"
                "Используй: `/order <ORDER_ID>`\n"
                "Пример: `/order 12345`",
                parse_mode='Markdown'
            )
            return
        
        order_id = command_parts[1].strip()
        
        # Получение информации об ордере
        try:
            order_data = catfee_client.get_order(order_id)
            
            await message.answer(
                get_order_status_message(order_data),
                parse_mode='Markdown'
            )
            
        except CatFeeAPIError as e:
            logger.error(f"CatFee API error in order command: {e}")
            await message.answer(
                get_error_message(f"Ошибка CatFee API: {e}"),
                parse_mode='Markdown'
            )
            
    except Exception as e:
        logger.error(f"Error in order command: {e}")
        await message.answer(get_error_message("Ошибка при получении статуса ордера"))


@router.message(Command("account"))
async def account_command(message: Message) -> None:
    """Обработчик команды /account."""
    try:
        # Получение информации об аккаунте
        try:
            account_data = catfee_client.get_account()
            
            await message.answer(
                get_account_info_message(account_data),
                parse_mode='Markdown'
            )
            
        except CatFeeAPIError as e:
            logger.error(f"CatFee API error in account command: {e}")
            await message.answer(
                get_error_message(f"Ошибка CatFee API: {e}"),
                parse_mode='Markdown'
            )
            
    except Exception as e:
        logger.error(f"Error in account command: {e}")
        await message.answer(get_error_message("Ошибка при получении информации об аккаунте"))


@router.message(F.text)
async def handle_text(message: Message) -> None:
    """Обработчик текстовых сообщений."""
    # Если сообщение начинается с TRON-адреса, предлагаем создать ордер
    text = message.text.strip()
    if is_valid_tron_address(text):
        await message.answer(
            f"💡 **Обнаружен TRON-адрес!**\n\n"
            f"Адрес: `{text}`\n\n"
            f"Хочешь создать ордер на покупку энергии?\n"
            f"Используй команду: `/buy {text}`",
            parse_mode='Markdown'
        )
    else:
        await message.answer(
            "❓ **Не понимаю команду**\n\n"
            "Используй /start для начала работы или /help для справки",
            parse_mode='Markdown'
        )


async def main() -> None:
    """Основная функция запуска бота."""
    try:
        # Создание бота и диспетчера
        bot = Bot(token=settings.bot_token)
        dp = Dispatcher()
        
        # Регистрация роутера
        dp.include_router(router)
        
        # Запуск бота
        logger.info("Starting bot...")
        await dp.start_polling(bot)
        
    except Exception as e:
        logger.error(f"Error starting bot: {e}")
        sys.exit(1)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
