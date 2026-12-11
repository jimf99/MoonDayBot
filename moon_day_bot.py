import json
import os
import random
from pathlib import Path

import discord
from discord import app_commands
from discord.ext import commands


BASE_DIR = Path(__file__).resolve().parent
KNOWLEDGE_DIR = BASE_DIR / "knowledge"


def load_json(name):
    with (KNOWLEDGE_DIR / name).open("r", encoding="utf-8") as file:
        return json.load(file)


def load_questions():
    return load_json("quiz.json")


class MoonDayBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        await self.tree.sync()


bot = MoonDayBot()


@bot.tree.command(name="moon-day", description="Learn about International Moon Day.")
async def moon_day(interaction: discord.Interaction):
    data = load_json("moon_day.json")
    embed = discord.Embed(
        title=data["title"],
        description=data["summary"],
        color=discord.Color.from_rgb(220, 20, 60),
    )
    embed.add_field(name="Date", value=data["date"], inline=True)
    embed.add_field(name="History", value=data["history"], inline=False)
    embed.add_field(name="Key goals", value="\n".join(f"- {goal}" for goal in data["goals"]), inline=False)
    embed.add_field(name="Future of lunar exploration", value=data["lunar_future"], inline=False)
    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="rover", description="Learn about Canadian lunar rover operations.")
async def rover(interaction: discord.Interaction):
    data = load_json("rovers.json")
    embed = discord.Embed(
        title=data["title"],
        description=data["summary"],
        url=data["source"],
        color=discord.Color.from_rgb(35, 150, 190),
    )
    embed.add_field(name="Architecture", value="\n".join(f"- {item}" for item in data["architecture"]), inline=False)
    embed.add_field(name="Ground software", value="\n".join(f"- {item}" for item in data["software"]), inline=False)
    embed.add_field(name="Canadian rover examples", value=", ".join(data["examples"]), inline=False)
    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="quiz", description="Take a random lunar trivia quiz.")
async def quiz(interaction: discord.Interaction):
    item = random.choice(load_questions())
    view = QuizView(item)
    await interaction.response.send_message(item["question"], view=view)


class QuizView(discord.ui.View):
    def __init__(self, item):
        super().__init__(timeout=60)
        self.item = item

        for option in item["options"]:
            self.add_item(QuizButton(label=option, answer=item["answer"], fact=item["fact"]))


class QuizButton(discord.ui.Button):
    def __init__(self, label, answer, fact):
        super().__init__(label=label, style=discord.ButtonStyle.primary)
        self.answer = answer
        self.fact = fact

    async def callback(self, interaction: discord.Interaction):
        if self.label == self.answer:
            message = f"Correct! {self.fact}"
        else:
            message = f"Not quite. The answer is **{self.answer}**. {self.fact}"

        await interaction.response.edit_message(content=message, view=None)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")


def main():
    token = os.getenv("DISCORD_BOT_TOKEN")
    if not token:
        raise RuntimeError("DISCORD_BOT_TOKEN is not set")
    bot.run(token)


if __name__ == "__main__":
    main()
