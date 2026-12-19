from __future__ import annotations

import random
import discord
from discord.ext import commands

# A cozy palette for our coffee descriptions
_ADJECTIVES = [
    "silky", "warm", "sun‑kissed", "gentle", "velvety", "soft", "cozy", "dreamy",
    "whispering", "serene"
]
_FLAVORS = [
    "caramel sunrise", "sea‑salted vanilla", "cinnamon tide", "hazelnut breeze",
    "chocolate drift", "almond foam", "lavender mist", "maple wave"
]
_SIZES = {"small": "☕️ Small", "medium": "☕️ Medium", "large": "☕️ Large"}
_TYPES = {"espresso": "Espresso", "drip": "Drip Brew", "french_press": "French Press"}

class BrewCoffeeView(discord.ui.View):
    """A simple view with a “Take Sip” button for a personal coffee experience."""
    def __init__(self, user: discord.User):
        super().__init__(timeout=180)  # 3 minutes before the view expires
        self.user = user

    @discord.ui.button(label="Take Sip", style=discord.ButtonStyle.primary, emoji="☕")
    async def sip(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Ensure only the original brewer can sip their cup
        if interaction.user.id != self.user.id:
            await interaction.response.send_message(
                "This cup belongs to someone else. Brew your own to enjoy a sip!",
                ephemeral=True
            )
            return

        embed = discord.Embed(
            title="A Gentle Sip",
            description=(
                "You bring the cup to your lips, feeling the warm sea breeze mingle "
                "with the coffee’s aroma. A calm moment settles within, ready for the day."
            ),
            color=discord.Color(0xC54FB5)
        )
        await interaction.response.send_message(embed=embed, view=None)

        # Disable the button after a successful sip
        button.disabled = True
        await interaction.message.edit(view=self)


class CozyCoffeeCog(commands.Cog):
    """Cog that lets members brew a virtual cup of coffee and enjoy a cozy sip."""
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.hybrid_command(
        name="brew_coffee",
        description="Brew a cozy cup of virtual coffee with gentle ocean vibes."
    )
    async def brew_coffee(
        self,
        ctx: commands.Context,
        size: str = "medium",
        coffee_type: str = "drip"
    ):
        """Create a coffee embed with random cozy descriptors and a sip button."""
        size_key = size.lower()
        type_key = coffee_type.lower()

        # Validate size and type, fall back to defaults if needed
        size_label = _SIZES.get(size_key, _SIZES["medium"])
        type_label = _TYPES.get(type_key, _TYPES["drip"])

        adjective = random.choice(_ADJECTIVES)
        flavor = random.choice(_FLAVORS)

        embed = discord.Embed(
            title="Your Cozy Brew",
            description=(
                f"**{size_label} {type_label}** brewed with a {adjective} touch of {flavor}.\n"
                "Take a moment, breathe in the salty air, and enjoy your cup."
            ),
            color=discord.Color(0xC54FB5)
        )
        embed.set_thumbnail(url="https://i.imgur.com/5Yg6e2L.png")  # A simple coffee cup image

        view = BrewCoffeeView(user=ctx.author)
        await ctx.send(embed=embed, view=view)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(CozyCoffeeCog(bot))
