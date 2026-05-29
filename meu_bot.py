from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

# SUBSTITUA A LINHA ABAIXO PELO TOKEN QUE O BOTFATHER TE DEU
TOKEN = "8651703409:AAFnHJPEqbHZ1tg9AXPB9172UqpF33yIoks"

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Pega o texto que você enviou e responde com o mesmo texto
    print(f"Mensagem recebida: {update.message.text}")
    await context.bot.send_message(chat_id=update.effective_chat.id, text=f"Você disse: {update.message.text}")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    
    # Faz o bot responder a qualquer mensagem de texto
    echo_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), echo)
    application.add_handler(echo_handler)
    
    print("Bot rodando... pressione Ctrl+C para parar.")
    application.run_polling() 
    
