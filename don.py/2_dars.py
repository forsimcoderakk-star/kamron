from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton,InlineKeyboardButton,InlineKeyboardMarkup,ReplyKeyboardRemove
from aiogram.utils import executor


token = "8429117299:AAH0HsrRTxdiv1sYRRw1fhs5_0c2qgEILpA"
bot = Bot(token=token)
dp = Dispatcher(bot=bot)


keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.add(KeyboardButton(text='Birinchi button'))
keyboard.add(KeyboardButton(text='ikkinchi button'))

inline_btn = InlineKeyboardMarkup()
inline_btn.add(InlineKeyboardButton(text="birinchi inline button",callback_data='birinchi'))

# lambda message: message.text == 'user almashtirish',
# lambda c: c.data == 'first'



@dp.message_handler(commands='start')
async def start(m:types.Message):
    await m.answer("salom bu bot ishga tushdi!",reply_markup=inline_btn)
@dp.message_handler(commands='start2')
async def start(m:types.Message):
    await m.answer("salom bu bot ishga tushdi!",reply_markup=keyboard)

@dp.message_handler(lambda c : c.text == 'Birinchi button')
async def inline_button_answer(m:types.Message):
    await m.answer("salom birinchi  button bosildi!")


if __name__ == '__main__':
    executor.start_polling(dp,skip_updates=True)