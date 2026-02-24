import telebot
import psycopg2

BOT_TOKEN = "8757524703:AAHOMfjTuYdKC5Tw8X6ZGNRsgpAWgD6B74c"
bot = telebot.TeleBot(BOT_TOKEN)

connection = psycopg2.connect(
    host="localhost",
    database="grancum",
    user="postgres",
    password="MH2012"
)
cursor = connection.cursor()

def exists_user(tg_id):
    select = '''
        SELECT * FROM users WHERE tg_id = (%s);
    '''
    cursor.execute(select, (tg_id,))
    connection.commit()
    user = cursor.fetchone()
    if user:
        return True
    return False

@bot.message_handler(commands=["start"])
def start(message):
    tg_id = str(message.from_user.id)
    if exists_user(tg_id):
        bot.reply_to(message, "Hello")
    else:
        bot.reply_to(message, "User not found")

bot.polling()