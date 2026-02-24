import jinja2
import telebot
from fastapi import FastAPI, Form, Request
import uvicorn
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import psycopg2

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

BOT_TOKEN = "8757524703:AAHOMfjTuYdKC5Tw8X6ZGNRsgpAWgD6B74c"
bot = telebot.TeleBot(BOT_TOKEN)

connection = psycopg2.connect(
    host="localhost",
    database="grancum",
    user="postgres",
    password="MH2012"
)
cursor = connection.cursor()

create_table = '''
    CREATE TABLE IF NOT EXISTS users(
        id SERIAL PRIMARY KEY,
        username TEXT NOT NULL,
        tg_id TEXT NOT NULL,
        create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
    );
'''
cursor.execute(create_table)
connection.commit()

@app.get("/",response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/Login")
def login(username: str = Form(...), id: str = Form(...)):
    select = '''
        SELECT * FROM users WHERE tg_id = (%s);
    '''
    cursor.execute(select, (id,))
    connection.commit()
    user = cursor.fetchone()

    if user:
        return {"succes": False, "message": "You are already registered"}
    else:
        insert = '''
            INSERT INTO users (username, tg_id) VALUES (%s, %s);
        '''
        cursor.execute(insert, (username, id,))
        connection.commit()
        return {"succes": True, "message": "You are registered"}

@app.get("/api/send_message",response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("message.html", {"request": request})

@app.post("/api/send_message")
def message(username: str = Form(...), id: str = Form(...), problem: str = Form(...)):
    select = '''
        SELECT * FROM users WHERE tg_id = (%s);
    '''
    cursor.execute(select, (id,))
    connection.commit()
    user = cursor.fetchone()

    if user:
        bot.send_message(6422967638, f"Username: {username}\nTelegram Id: {id}\nProblem: {problem}")
        return {"succes": True, "message": "Your problem has been sended"}
    else:
        return {"Succes": False, "message": "You has not been registered"}

uvicorn.run(app, host="127.0.0.1", port=8000)
