import random

import discord
from discord.ext import commands

class DailyOceanFortune(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.fortunes = [
            "The waves will carry you to new beginnings.",
            "A hidden treasure lies beneath the surface of your life.",
            "The tide of change is in your favor today.",
            "Find peace in the rhythm of the ocean.",
            "Your dreams are closer than you think.",
            "Breathe in the salty air for clarity.",
            "A gentle breeze brings opportunities your way.",
            "Trust the flow of the sea; it knows the best path.",
            "You are stronger than the stormiest of seas.",
            "May your day be as calm as the evening tide."
        ]

    @commands.hybrid_command(name="ocean_fortune", description="Receive a calming ocean-themed fortune.")
    async def ocean_fortune(self, ctx: commands.Context):
        fortune = random.choice(self.fortunes)
        embed = discord.Embed(
            title="🌊 Ocean Fortune 🌊",
            description=fortune,
            color=discord.Color(0xC54FB5)
        )
        await ctx.send(embed=embed)

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(DailyOceanFortune(bot))
