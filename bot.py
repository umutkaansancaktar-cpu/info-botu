import pyttsx3
import requests
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents, help_command=None)

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def get_weather(city):
    url = f"https://wttr.in/{city}?format=%C+%t&m"
    response = requests.get(url)
    return response.text.strip()

def get_info():
    url = f"https://api.popcat.xyz/v2/fact"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data.get("message", {}).get("fact", "No fact available.")
    else:
        print(f"Error fetching fact: {response.status_code}")
        return "Could not retrieve a fact at this time."

def get_weather_ascii(weather_info):
    text = weather_info.lower()
    if any(word in text for word in ["thunder", "storm"]):
        return r"""
           .-.
        .-(   ).
       (___(__)__)
         /_  /_
          /  /
        """
    elif any(word in text for word in ["rain", "drizzle", "shower"]):
        return r"""
           .-.
        .-(   ).
       (___(__)__)
        / / / / /
       / / / / /
        """
    elif any(word in text for word in ["snow", "sleet", "blizzard"]):
        return r"""
           .-.
        .-(   ).
       (___(__)__)
        *  *  *
       *  *  *
        """
    elif any(word in text for word in ["cloud", "overcast", "mist", "fog"]):
        return r"""
           .--.
        .-(    ).
       (___.__)__)
        """
    elif any(word in text for word in ["sun", "clear"]):
        return r"""
          \   /
           .-.
        ― (   ) ―
           `-’
          /   \
        """
    else:
        return r"""
          \  /
        _ /"".-.
          \_(   ).
          /(___(__)
        """

@bot.command()
async def weather(ctx, *, city: str):
    weather_info = get_weather(city)
    art = get_weather_ascii(weather_info)
    await ctx.send(f"Hava durumu: **{weather_info}**\n```{art}```")
    speak(f"hava durumu: {weather_info}")

@bot.command()
async def info(ctx):
    info = get_info()
    await ctx.send(f"interesting fact: **{info}**")
    speak(f"interesting fact: {info}")

@bot.command()
async def help(ctx):
    await ctx.send("Kullanılabilir komutlar:\n!weather <şehir> - Belirtilen şehrin hava durumunu gösterir\n!info - İlginç bilgiler gösterir")

bot.run('bot_token')  # Replace 'bot_token' with your actual bot token