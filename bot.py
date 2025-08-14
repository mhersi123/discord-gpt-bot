import discord
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

# Setup
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_TOKEN")
client_gpt = OpenAI(api_key=OPENAI_API_KEY)

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"We have logged in as {client.user}")

@client.event
async def on_message(message):
    # Avoid replying to itself
    if message.author == client.user:
        return

    # Trigger prefix
    if message.content.startswith("!ask "):
        user_question = message.content[5:]

        # Query OpenAI
        try:
            response = client_gpt.responses.create(
            model="gpt-3.5-turbo",
            instructions='You are a discord bot that is a helpful assistant.',
            input=user_question,
            )
            answer = response.output[0].content[0].text.strip()
        except Exception as e:
            answer = f"Error: {str(e)}"

        await message.channel.send(answer)

# Start the bot
client.run(DISCORD_TOKEN)
