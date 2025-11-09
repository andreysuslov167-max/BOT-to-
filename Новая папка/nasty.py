from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

token = ("8372901129:AAEx5unvGKC9uvQTmkMfbDzDFjku9hScLzc")

#прописаваю сами команды
async def start_command(update ,context):
    await update.message.reply_text("Привет это визитка для салона-красоты *Надежда*")

async def help_command(update ,context):
    await update.message.reply_text("/number-узнать номер телефона" \
    "/services-узнать все услуги")

async def number_command(update ,context):
    await update.message.reply_text("+7 234 174 94 56(звонить и писать по WhatsApp)")

async def services_command(update ,context):
    await update.message.reply_text("Прически Женские-от 500 рублей" \
    "Ногти-от 1000 рублей" \
    "Массаж-от 1500 рублей")

def main():
    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start",start_command ))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("number",number_command ))
    app.add_handler(CommandHandler("services", services_command))

    print("Бот запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()
