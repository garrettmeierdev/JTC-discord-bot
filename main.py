TOKEN = 'YOUR TOKEN HERE'

import discord
from discord.ext import commands

create_room_id = #yourChannelIDHere

intents = discord.Intents.default()
intents.voice_states = Truemk
intents.members = True

bot = commands.Bot(command_prefix=";", intents=intents)

temp_channels = set()

@bot.event
async def on_ready():
	print(f"Logged in as {bot.user}")
	
@bot.event
async def on_voice_state_update(member,before,after):
	if after.channel and after.channel.id == create_room_id:
		guild=member.guild
		category=after.channel.category
		
		overwrites = {
			guild.default_role: discord.PermissionOverwrite(connect=True),
			member: discord.PermissionOverwrite(manage_channels=True,move_members=True)
		}
		
		new_vc = await guild.create_voice_channel(
			name = f"{member.display_name}'s session",
			category=category,
			overwrites = overwrites
		)
		temp_channels.add(new_vc.id)
		await member.move_to(new_vc)
		
	if before.channel and before.channel.id in temp_channels:
		if len(before.channel.members) == 0:
			temp_channels.remove(before.channel.id)
			await before.channel.delete()
			
bot.run(TOKEN)
