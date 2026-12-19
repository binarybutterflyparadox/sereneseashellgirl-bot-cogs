from __future__ import annotations

import random
from typing import List

import discord
from discord import app_commands
from discord.ext import commands


class _JournalEntryModal(discord.ui.Modal, title="Your Cozy Reflection"):
    entry = discord.ui.TextInput(
        label="Write your thoughts",
        style=discord.TextStyle.paragraph,
        placeholder="Let the tide of thoughts flow...",
        required=True,
        max_length=1000,
    )

    def __init__(self, prompt: str, user: discord.User):
        super().__init__()
        self.prompt = prompt
        self.user = user

    async def on_submit(self, interaction: discord.Interaction) -> None:
        embed = discord.Embed(
            title="🪣 Your Cozy Reflection",
            description=f"**Prompt:** {self.prompt}\n\n**Your entry:**\n{self.entry.value}",
            color=discord.Color(0xC54FB5),
        )
        embed.set_footer(text="May your words settle like gentle shells on the shore.")
        await interaction.response.send_message(embed=embed, ephemeral=True)


class _JournalPromptView(discord.ui.View):
    def __init__(self, prompt: str, user: discord.User):
        super().__init__(timeout=180)
        self.prompt = prompt
        self.user = user

    @discord.ui.button(label="✍️ Write", style=discord.ButtonStyle.primary, emoji="🖋️")
    async def write_button(
        self, interaction: discord.Interaction, button: discord.ui.Button
    ) -> None:
        if interaction.user != self.user:
            await interaction.response.send_message(
                "This button is just for the person who invoked the prompt.", ephemeral=True
            )
            return

        modal = _JournalEntryModal(self.prompt, self.user)
        await interaction.response.send_modal(modal)


class CozyJournalCog(commands.Cog):
    """Cozy journal prompts for a calm seaside morning."""

    _PROMPTS: List[str] = [
        "Describe the sound of waves you hear in your mind today.",
        "What small shell would you pick up right now, and why?",
        "Write about a memory that feels as warm as a sunrise over the sea.",
        "If your thoughts were a tide, how would they rise and fall today?",
        "Imagine a cozy coffee cup on a balcony overlooking the ocean—what do you sip?",
        "What gentle habit would you like to nurture like a sea‑grass swaying in the current?",
        "Recall a moment when you felt as peaceful as a still lagoon.",
        "If you could send a message in a bottle, what comforting words would you write?",
        "Describe the feeling of soft sand between your toes in a single sentence.",
        "What tiny gratitude are you holding onto like a smooth pebble?",
    ]

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.hybrid_command(
        name="journal_prompt",
        description="Receive a gentle daily writing prompt and share your thoughts.",
    )
    async def journal_prompt(self, ctx: commands.Context) -> None:
        """Send a random journal prompt with an interactive button."""
        prompt = random.choice(self._PROMPTS)
        embed = discord.Embed(
            title="📖 Cozy Journal Prompt",
            description=prompt,
            color=discord.Color(0xC54FB5),
        )
        embed.set_footer(text="Take a slow sip of thought and let the tide carry it away.")
        view = _JournalPromptView(prompt, ctx.author)
        await ctx.send(embed=embed, view=view)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(CozyJournalCog(bot))
