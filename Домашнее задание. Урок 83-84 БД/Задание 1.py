# Задание 1
# Продолжите работать над ботом - викториной. Попробуйте доделать
# его до состояния, когда он обрабатывает клики по кнопкам и отвечает,
# правильно ответил пользователь или нет.

questions = [
    {
        "question": "Какой язык программирования используется для веб-разработки?",
        "options": ["Python", "JavaScript", "C++"],
        "answer": "JavaScript"
    },
    {
        "question": "Что такое HTML?",
        "options": ["Язык разметки", "Язык программирования", "Протокол передачи"],
        "answer": "Язык разметки"
    }
]

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler, CallbackContext
import random


def start(update: Update, context: CallbackContext):
    update.message.reply_text("Привет! Давай сыграем в викторину! Используй команду /quiz для начала.")


def quiz(update: Update, context: CallbackContext):
    question = random.choice(questions)
    context.user_data['current_question'] = question
    buttons = [[InlineKeyboardButton(option, callback_data=option) for option in question['options']]]

    reply_markup = InlineKeyboardMarkup(buttons)
    update.message.reply_text(question['question'], reply_markup=reply_markup)


def answer(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()

    question = context.user_data['current_question']
    user_answer = query.data
    correct_answer = question['answer']

    if user_answer == correct_answer:
        query.edit_message_text(text=f"Правильно! {correct_answer} - это верный ответ!")
    else:
        query.edit_message_text(text=f"Неправильно! Правильный ответ: {correct_answer}.")


def main():
    updater = Updater("YOUR_TOKEN_HERE", use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("quiz", quiz))
    dp.add_handler(CallbackQueryHandler(answer))

    updater.start_polling()
    updater.idle()


if __name__ == '__main__':
    main()