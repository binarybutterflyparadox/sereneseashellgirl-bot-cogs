import random
from discord.ext import commands
import discord

class DailyCozyCompliment(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.compliments = [
            "You have a way of bringing joy to those around you.",
            "Your smile is contagious and brightens everyone's day.",
            "You have a wonderful sense of humor that makes life more enjoyable.",
            "Your kindness is a true gift to others.",
            "You have a unique talent that inspires those who know you.",
            "Your creativity knows no bounds and it's truly amazing.",
            "You have an incredible ability to make others feel heard and valued.",
            "Your strength is admirable and you face challenges with grace.",
            "You have a heart full of compassion and empathy.",
            "You bring a sense of calm and peace wherever you go."
        ]

    @commands.hybrid_command(name="daily_compliment", description="Receive a warm, personalized compliment to start your day.")
    async def daily_compliment(self, ctx: commands.Context):
        compliment = random.choice(self.compliments)
        embed = discord.Embed(
            title="Daily Compliment Bottle",
            description=f"Today's Compliment: {compliment}",
            color=discord.Color(0xC54FB5)
        )
        await ctx.send(embed=embed)

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(DailyCozyCompliment(bot))
