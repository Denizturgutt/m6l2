# This example requires the 'message_content' intent.
from discord.ext import commands
import discord
from a import fn1

intents = discord.Intents.all()
intents.message_content = True

client = commands.Bot(intents=intents,command_prefix= "analog")

@client.event
async def on_ready():
    print(f'We have logged in as {client.user}')


@client.command()
async def merhaba(ctx):
    await ctx.send("analog.Merhabalar")


@client.command()
async def selamlar(ctx,*,tamamdir):
    mesaj = await ctx.send("Görsel yaratılıyor")
    fn1(tamamdir)
    await mesaj.edit(content ="Resin geliyor tut")
    with open("decoded_image.png","rb")   as asd:
        kelime = discord.File(asd)
    await ctx.send(file = kelime)
 






client.run('MTI0OTc0NzI2NzgyMTUwNjY0Mg.G20B9G.YzT_JK28wP2IjNYxzYMMps8AYMm8ePKy1CoO5I')


