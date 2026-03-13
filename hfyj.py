import telebot
from telebot import types
import random

TOKEN = "8675906853:AAEFmr_xIf--1or7AVGJOfdPijRF2shT79E"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "ПРИВЕТ! я твой бот для генерации рандомных чисел. Напиши /random или /dice")
    
@bot.message_handler(commands=["random"])
def random_number(message):
    num = random.randint(1, 100)
    bot.send_message(message.chat.id, f"Ваше число: {num} ")

@bot.message_handler(commands=["dice"])
def dice(message):
    num = random.randint(1, 6)
    bot.send_message(message.chat.id, f"Выпало: {num}")

bot.poiling()