from discord.ext import commands, tasks
from pyfiglet import Figlet
import discord
from webserver import keep_alive


# THIS WAS MADE BY https://t.me/IabeI /\ feel free to reech out to me 


prefix = '-'  # change to whatever prefix you want

fig = Figlet(font='standard')  # Change fonts here, try 'banner' for readability
fig_small = Figlet(font='small')  # use 'short' for very small text (doesn't work well with characters like 'Q')

# ------------------------ #

client = commands.Bot(command_prefix="-")

@client.event
async def on_ready():
    print('bot ready!')

    servers = len(client.guilds)
    members = 0
    for guild in client.guilds:
        members += guild.member_count - 1

    await client.change_presence(activity = discord.Activity(
        type = discord.ActivityType.watching,
        name = f'{servers} servers and {members} members'
    ))

client.remove_command('help')


def to_ascii(_input, small=False):
    if small:
        ascii_text = fig_small.renderText(_input)
    else:
        ascii_text = fig.renderText(_input)
    ascii_text = ascii_text.replace('```', '`​`​`')  # backticks with zero-width spaces just in case
    return'```\n' + ascii_text + '\n```'


@client.command(name='ascii')
async def _ascii(ctx, *, _input):
    ascii_text = to_ascii(_input)
    if len(ascii_text) > 2000:
        ascii_text = to_ascii(_input, True)
        if len(ascii_text) > 2000:
            await ctx.send('Error: Input is too long')
            return
    await ctx.send(ascii_text)


@_ascii.error
async def ascii_error(ctx, error):
    if isinstance(error, commands.errors.MissingRequiredArgument):
        await ctx.send('Error: Input not provided')


@client.command()
async def servers(ctx):
    messages = []
    for guild in client.guilds:
         messages.append(f"{guild.name}")
    await ctx.send("\n".join(messages))


@client.command(pass_context=True)
async def broadcast(ctx, *, msg):
    for server in client.guilds:
        for channel in server.text_channels:
            try:
                await channel.send(msg)
            except Exception:
                continue
            else:
                break



@client.command()
async def test(ctx):
    print('test complete')
    await ctx.send('hi')





token ="INSERT YOUR DISCORD BOT TOKEN HERE"


keep_alive()

client.run(token, bot=True)
