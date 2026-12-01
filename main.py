import discord
from discord.ext import commands
from model import get_class
import os
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

def get_duck_image_url():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''The duck command returns the photo of the duck'''
    print('hello')
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def classificar(ctx):
    if not ctx.message.attachments:
        await ctx.send("Envie uma imagem.")
    else:
        imagem = ctx.message.attachments[0]
        caminho = imagem.filename
        await imagem.save(caminho)
        classe, confianca = get_class(caminho)
        if classe == "Desconhecido":
            await ctx.send(
                "Desculpe, não tenho certeza do que "
                "está sendo mostrado na imagem."
            )
        else:
            porcentagem = confianca * 100
            await ctx.send(
                f"Eu reconheci: **{classe}**\n"
                f"Confiança: **{porcentagem:.1f}%**"
            )
        os.remove(caminho)


bot.run('')
