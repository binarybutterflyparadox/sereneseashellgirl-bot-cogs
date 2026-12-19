from __future__ import annotations

import random
import discord
from discord import app_commands
from discord.ext import commands

# Simple data for each tea type
_TEA_LIBRARY = {
    "green": {
        "name": "Green Tea",
        "description": (
            "A light, refreshing brew that awakens the senses while keeping the mind calm. "
            "Perfect for a quiet sunrise by the sea."
        ),
        "quote": "“In the stillness of the morning, the green leaves whisper peace.”"
    },
    "black": {
        "name": "Black Tea",
        "description": (
            "Bold and robust, this tea carries the strength of the tide. "
            "Sip slowly and feel the steady rhythm of the waves."
        ),
        "quote": "“Bold as the ocean, steady as the tide.”"
    },
    "herbal": {
        "name": "Chamomile Herbal Tea",
        "description": (
            "A gentle, floral brew that eases the mind like a soft sea‑breeze. "
            "Ideal for winding down after a long day."
        ),
        "quote": "“Let the blossoms carry your thoughts to tranquil shores.”"
    },
}


class _TeaSelect(discord.ui.Select):
    """Dropdown that lets a user pick a tea."""

    def __init__(self) -> None:
        options = [
            discord.SelectOption(label=info["name"], value=key, description=info["description"][:60])
            for key, info in _TEA_LIBRARY.items()
        ]
        super().__init__(
            placeholder="Choose a tea to brew…",
            min_values=1,
            max_values=1,
            options=options,
        )

    async def callback(self, interaction: discord.Interaction) -> None:
        tea_key = self.values[0]
        tea = _TEA_LIBRARY[tea_key]

        embed = discord.Embed(
            title=f"☕ Your {tea['name']} is ready!",
            description=tea["description"],
            color=discord.Color(0xC54FB5),
        )
        embed.add_field(name="Cozy Quote", value=tea["quote"], inline=False)
        embed.set_footer(text="Take a gentle sip and enjoy the moment.")

        await interaction.response.edit_message(embed=embed, view=self.view)


class _TeaView(discord.ui.View):
    """View containing the tea selection dropdown."""

    def __init__(self) -> None:
        super().__init__(timeout=180)  # 3 minutes before the view disables
        self.add_item(_TeaSelect())

    async def on_timeout(self) -> None:
        # Disable all children when the view expires
        for child in self.children:
            child.disabled = True
        # Try to edit the original message; ignore if it fails (e.g., message deleted)
        try:
            await self.message.edit(view=self)
        except Exception:
            pass


class CozyTeaBrew(commands.Cog):
    """Cog providing a gentle tea‑brewing interactive command."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.hybrid_command(
        name="brew_tea",
        description="Select a soothing tea to brew and receive a calming description.",
    )
    async def brew_tea(self, ctx: commands.Context) -> None:
        """Send an embed with a dropdown to choose a tea."""
        embed = discord.Embed(
            title="🍃 Choose Your Tea",
            description="Select a tea from the menu below and let its calm wash over you.",
            color=discord.Color(0xC54FB5),
        )
        view = _TeaView()
        message = await ctx.send(embed=embed, view=view)
        # Store a reference so the view can edit the message on timeout
        view.message = message


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(CozyTeaBrew(bot))
