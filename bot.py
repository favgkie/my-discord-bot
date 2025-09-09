import discord
import random

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

respuestas = [
    "¿Eso es todo? Esperaba más de ti...",
    "Interesante. Lo anotaré en mi lista de 'cosas que no me importan'.",
    "¿En serio? ¿Eso es lo mejor que puedes hacer?",
    "Bravo ... casi me río.",
    "Lo siento, estaba ocupado siendo genial. ¿Decías?",
    "Si tuviera un crypto por cada vez que alguien me dice eso...",
    "Error 404: Respuesta inteligente no encontrada.",
    "¿Quieres que llame a alguie que sí se preocupe?",
    "Claro, como no... *enrolla ojos*",
    "Tu mensaje ha sido añadido a la cola de ignorados."
]

@client.event
async def on_ready():
    print(f'Bot conectado como {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if client.user in message.mentions or random.random() < 0.3:  
        respuesta = random.choice(respuestas)
        await message.reply(respuesta)

with open('token.txt', 'r') as f:
    token = f.read().strip()

client.run(token)