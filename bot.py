import discord
import requests
from discord.ext import commands
import os
import random
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def meme(ctx):
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def spider_meme(ctx):
    img_name = random.choice(os.listdir('images/spidermemes'))
    with open(f'images/spidermemes/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def efecto_invernadero(ctx):
    await ctx.send(f'el efect invernadero es el proceso de la atmosphera para que el plneta tierra se caliente pero la actividada humana lo ha intencificado y por eso es que hay tanto calor ')

@bot.command()
async def rayos_UV(ctx):
    await ctx.send(f'los rayos UV son una honda de calor que probiene del sol antes estas hondas las bloqueaba la capa de ozono pero con la contaminación la capa de ozono se ha hido desgastando probocanto que los rayos entren a la tierra y nos hagan daño')

@bot.command()
async def CFCs (ctx):
    await ctx.send(f'los CFCs son un quimico su nombre completo es: clorofluorocarbonos estos gases son producidos normalmente por los refrijeradores estod gases tardan 25 años en llegar a la capa de ozono si quieres saber mas de lo que asen escribeme rayos_UV')

bot.run("MTQ5Mzc1Mzg3NzE3NzE3NjE1NA.GwEm41.xtjx8kc97Hn52GlOFaxM3SKxzOKMiFAgPW12TU")