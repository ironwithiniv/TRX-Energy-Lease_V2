"""Reply keyboard layouts for the TRX energy bot."""

from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="⚡ Quick Rental"),
            KeyboardButton(text="👤 Profile"),
            KeyboardButton(text="📝 Custom Rental"),
        ],
        [
            KeyboardButton(text="💰 Price"),
            KeyboardButton(text="💬 About"),
        ],
    ],
    resize_keyboard=True,
    input_field_placeholder="Select an option below 👇",
)

