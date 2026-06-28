import discord
import os
from dotenv import load_dotenv
from discord.ext import commands
load_dotenv()

print("lancement du bot")
bot = commands.Bot(command_prefix='!', intents=discord.Intents.all())

@bot.event
async def on_ready(): 
    print("Bot allumé")
    
    try:   
        synced = await bot.tree.sync()
        print(f"Commandes slash synchronisées : {len(synced)}" )
    except Exception as e: 
        print(e)

@bot.event
async def on_message(message: discord.Message): 
    
    if message.author.bot:
        return
    if message.content.lower() == 'bonjour': 
        channel = message.channel
        author = message.author  
        await author.send("Comment tu vas ?")
    if message.content.lower() == 'bienvenue': 
        welcome_channel = bot.get_channel(1520152796941520919)
        await welcome_channel.send('bienvenue')

@bot.tree.command(name="test", description="tester les embed")
async def test(interaction: discord.Interaction):
    embed = discord.Embed(
        title="Test tittle",
        description="Description de l'embed",
        color=discord.Color.blue()
    )
    embed.add_field(name="Python", value="tester les embeds")
    embed.add_field(name="Python", value="tester les cmds")

    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="youtube", description='affiche ma chaine youtube')
async def youtube(interaction: discord.Interaction): 
    await interaction.response.send_message("voici ma chaine : https://www.youtube.com/@ArpusShorts0")

@bot.tree.command(name="warnguy", description="warn un mec")
async def warnguy(interaction: discord.Interaction, member: discord.Member):
    await interaction.response.send_message('Warn envoyé')
    await member.send("tu as reçu un warn")

@bot.tree.command(name="banguy", description="bannir un mec")
async def banguy(interaction: discord.Interaction, member: discord.Member):
    await interaction.response.send_message('Ban envoyé')
    await member.ban(reason='tkt')
    await member.send("Tu as été banni")

@bot.tree.command(name="debanguy", description="débannir un mec")
async def debanguy(interaction: discord.Interaction, member: discord.Member):
    await interaction.response.send_message('Deban envoyé')
    await member.unban(reason='tkt')
    await member.send("Tu as été débanni")

@bot.tree.command(name="spoxit", description="say the nword")
async def spoxit(interaction: discord.Interaction, member: discord.Member):
    await interaction.response.send_message('spoxita')
    await member.send("spoxita egoîsta")
        
bot.run(os.getenv('DISCORD_TOKEN'))