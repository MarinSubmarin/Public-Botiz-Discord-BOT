import discord
from discord.ext import commands
import logging 
from dotenv import load_dotenv
import os
import random
import asyncio

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log',encoding='utf-8',mode='w')
intents = discord.Intents.default()
intents.presences = True
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"gata joaca marlanilor - {bot.user.name}")
    await bot.change_presence(activity=discord.Game("Roblox"))

@bot.event
async def on_member_join(member):
    await member.send(f"bai giumbushlucule, treci la cs{member.name}")

@bot.event
async def on_message(message):
    

    if message.author == bot.user:
        return 

    if "botiz" in message.content.lower():
        await message.channel.send("ce vreti de la mine ma marlanilor!?")

    if "roblox" in message.content.lower():
        await message.channel.send("ROBLOX!? UNDE!?")

    if "lucas" in message.content.lower():
        x = random.randint(1,6)
        y = 0
        while y < x:
            await message.channel.send("<@334753347787554829>")
            y+=1
        if x == y:
            await message.channel.purge(limit = x)

    await bot.process_commands(message)

@bot.command()
async def roll(ctx):
    x = random.randint(1,100)
    await ctx.send(f"{x}")
    if x < 50:
        await ctx.send("ez sotron puiu")
    if x >= 50:
        await ctx.send ("pfaa o bagat hacku, bag pl merg pe roblox")

@bot.command()
async def clear(ctx, amount: int):
    await ctx.channel.purge(limit = amount+1)

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
