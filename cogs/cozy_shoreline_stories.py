from __future__ import annotations

import random
from typing import List

import discord
from discord.ext import commands


class _StoryView(discord.ui.View):
    """View containing a button to fetch another story."""

    def __init__(self, cog: "CozyShorelineStories", author_id: int):
        super().__init__(timeout=180)  # 3 minutes of inactivity
        self.cog = cog
        self.author_id = author_id

    @discord.ui.button(label="Another Tale", style=discord.ButtonStyle.primary, emoji="📖")
    async def another_tale(
        self, interaction: discord.Interaction, button: discord.ui.Button
    ) -> None:
        # Only the original command user may press the button
        if interaction.user.id != self.author_id:
            await interaction.response.send_message(
                "This button is just for the person who requested the story 🌊",
                ephemeral=True,
            )
            return

        story = self.cog._get_random_story()
        embed = discord.Embed(
            title="🌅 A New Seaside Story",
            description=story,
            color=discord.Color(0xC54FB5),
        )
        await interaction.response.edit_message(embed=embed, view=self)


class CozyShorelineStories(commands.Cog):
    """A cozy cog that shares short seaside stories."""

    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self._stories: List[str] = [
            "A lone seashell whispered secrets of distant tides, reminding us that every wave carries a story.",
            "Morning mist curled around the pier like a soft blanket, inviting the sunrise to paint the sea gold.",
            "A curious dolphin leapt over the horizon, its splash echoing the rhythm of a gentle heartbeat.",
            "The sand cradled tiny footprints, each one a promise that the shore will always welcome you back.",
            "Seagulls sang above the calm water, their melody weaving together the threads of wind and wonder.",
            "A weathered lighthouse blinked patiently, guiding wandering thoughts back to the calm of the coast.",
            "Driftwood drifted ashore, its grain telling tales of voyages that never quite reached their end.",
            "A gentle tide rolled in, pulling away worries like shells carried out to sea.",
            "The horizon glimmered with pastel hues, a reminder that every day begins with a fresh palette.",
            "A shy hermit crab emerged from its shell, daring to explore the world one tiny step at a time.",
        ]

    def _get_random_story(self) -> str:
        """Return a random story from the list."""
        return random.choice(self._stories)

    @commands.hybrid_command(
        name="shoreline_story",
        description="Receive a gentle seaside story to start your day.",
    )
    async def shoreline_story(self, ctx: commands.Context) -> None:
        """Send a random seaside story with an interactive button."""
        story = self._get_random_story()
        embed = discord.Embed(
            title="🌊 A Seaside Story",
            description=story,
            color=discord.Color(0xC54FB5),
        )
        view = _StoryView(self, author_id=ctx.author.id)
        await ctx.send(embed=embed, view=view)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(CozyShorelineStories(bot))
