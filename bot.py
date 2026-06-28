import discord

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print("Bot connecté :", client.user)

client.run("MTUyMDg3NTQ0MDE3OTI0OTM2Mg.GXgVn_.9PcFZAx9S3p43z5tHu55IDY4-5sN_orfQyKhhw")