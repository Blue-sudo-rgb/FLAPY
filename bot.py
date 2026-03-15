import discord
from discord.ext import commands
from discord import app_commands
import os  # Para pegar o token do ambiente

# ✅ Intents completos, incluindo leitura de mensagens
intents = discord.Intents.all()

# Prefixo + e bot
bot = commands.Bot(command_prefix="+", intents=intents)

# Quando o bot ligar
@bot.event
async def on_ready():
    print(f"O Bot {bot.user} está ligado!")

# Comando de prefixo
@bot.command()
async def ola(ctx):
    await ctx.send(f"Olá {ctx.author.mention}! Eu sou o Flappy.")

# Slash command
@bot.tree.command(name="ping", description="Responde Pong!")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!")

# Sincroniza comandos
@bot.event
async def on_connect():
    await bot.tree.sync()

# ✅ Pega o token do bot de forma segura via variável de ambiente
bot.run(os.getenv("DISCORD_TOKEN"))