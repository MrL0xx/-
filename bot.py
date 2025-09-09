import os
import time
from telegram import Update, ChatPermissions
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# Берём токен из переменной окружения
BOT_TOKEN = os.environ.get("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("Не найден BOT_TOKEN в переменных окружения!")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Проверяем, что пришло сообщение и оно равно 🎰
    if update.message and update.message.text == "🎰":
        chat_id = update.message.chat_id
        user_id = update.message.from_user.id
        message_id = update.message.message_id

        # Удаляем сообщение
        try:
            await context.bot.delete_message(chat_id=chat_id, message_id=message_id)
            print(f"Сообщение {message_id} удалено")
        except Exception as e:
            print("Ошибка при удалении сообщения:", e)

        # Замутить пользователя на 15 минут
        until_date = int(time.time()) + 15*60  # 15 минут
        permissions = ChatPermissions(
            can_send_messages=False,
            can_send_media_messages=False,
            can_send_polls=False,
            can_send_other_messages=False,
            can_add_web_page_previews=False,
            can_change_info=False,
            can_invite_users=False,
            can_pin_messages=False
        )
        try:
            await context.bot.restrict_chat_member(
                chat_id=chat_id,
                user_id=user_id,
                permissions=permissions,
                until_date=until_date
            )
            print(f"Пользователь {user_id} замучен на 15 минут")
        except Exception as e:
            print("Ошибка при муте пользователя:", e)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL, handle_message))
    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()
