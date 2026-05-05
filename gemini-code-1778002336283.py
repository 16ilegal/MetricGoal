import telebot
from telebot import types

# Substitua pelo Token que você vai pegar no @BotFather (passo abaixo)
TOKEN = 'SEU_TOKEN_AQUI'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def enviar_boas_vindas(message):
    bot.reply_to(message, "⚽ Bem-vindo ao HypeGrid Apostas!\nUse /analisar para ver as melhores oportunidades de hoje.")

@bot.message_handler(commands=['analisar'])
def analisar_jogos(message):
    bot.send_message(message.chat.id, "🤖 O robô está analisando os jogos do dia...")
    
    # Exemplo de palpite gerado pelo algoritmo
    palpite = (
        "🔥 **Oportunidade Encontrada!**\n\n"
        "🏆 Jogo: Manchester City vs Arsenal\n"
        "📈 Probabilidade Vitória Casa: 68%\n"
        "🎯 Palpite: Vitória Manchester City\n"
        "💡 Justificativa: O time da casa não perde há 10 jogos e o Arsenal tem 2 desfalques na defesa."
    )
    
    bot.send_message(message.chat.id, palpite, parse_mode="Markdown")

print("Bot rodando...")
bot.infinity_polling()