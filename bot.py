
import discord
from modelo import get_class
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.command()
async def inicio(ctx):
    await ctx.send(f"Hola, bienvenido a mi servidor, mi nombre es {bot.user}")


@bot.command()
async def suma(ctx, num1: int, num2: int):
    resultado = num1 + num2
    await ctx.send(f"La suma de los numero es: {resultado}")


@bot.command()
async def archivo(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{file_name}")
            await ctx.send(f"Recibi tu archivo y lo llame {file_name} en {file_url}")
            await ctx.send(get_class(model_path="./keras_model.h5", labels_path ="labels.txt", image_path=f"./{file_name}"))

bot.run("")

