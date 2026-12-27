import os

import discord
from discord import app_commands
from dotenv import load_dotenv


class Bot(discord.Client):
    def __init__(self) -> None:
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self) -> None:
        await self.tree.sync()


bot = Bot()


@bot.tree.command(description="Botun çalışıp çalışmadığını kontrol et.")
async def ping(interaction: discord.Interaction) -> None:
    await interaction.response.send_message("Pong!")


@bot.tree.command(description="Küçük bir sürpriz.")
async def surprise(interaction: discord.Interaction) -> None:
    await interaction.response.send_message("https://www.youtube.com/watch?v=XNQhDl4a9Ko")


@bot.tree.command(description="Bottan bir selam al.")
async def selam(interaction: discord.Interaction) -> None:
    await interaction.response.send_message("Selam!")


@bot.event
async def on_ready() -> None:
    print(f"{bot.user} olarak giriş yapıldı.")


if __name__ == "__main__":
    load_dotenv()
    bot.run(os.environ["DISCORD_BOT_TOKEN"])
