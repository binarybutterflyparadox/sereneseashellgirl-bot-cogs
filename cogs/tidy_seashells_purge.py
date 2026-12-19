from __future__ import annotations

import discord
from discord.ext import commands
from typing import Optional

COZY_COLOR = discord.Color(0xC54FB5)


class TidySeashellsCog(commands.Cog):
    """Cog providing a gentle purge command for a calm channel."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.hybrid_command(
        name="tidy_seashells",
        description="Gently clear recent messages for a calm, tidy channel.",
    )
    @commands.has_permissions(manage_messages=True)
    async def tidy_seashells(
        self,
        ctx: commands.Context,
        limit: int = 10,
        member: Optional[discord.Member] = None,
    ) -> None:
        """
        Purge recent messages.

        Parameters
        ----------
        ctx: commands.Context
            The invocation context.
        limit: int
            Number of recent messages to consider (max 100, default 10).
        member: Optional[discord.Member]
            If provided, only messages from this member are removed.
        """
        # Clamp limit to Discord's safe range
        limit = max(1, min(limit, 100))

        # Define a check function for optional member filtering
        def check(message: discord.Message) -> bool:
            return member is None or message.author == member

        # Perform the purge
        deleted = await ctx.channel.purge(limit=limit, check=check, bulk=True)

        # Prepare a cozy embed response
        embed = discord.Embed(
            title="🌊 Seashells Swept Away",
            description=(
                f"Deleted **{len(deleted)}** message{'s' if len(deleted) != 1 else ''}"
                + (f" from {member.mention}" if member else "")
                + ".\nThe tide feels a little calmer now."
            ),
            color=COZY_COLOR,
        )
        embed.set_footer(text="Serene Seashell Girl • Keep the shore tidy")
        await ctx.send(embed=embed, delete_after=15)

    @tidy_seashells.error
    async def tidy_seashells_error(
        self, ctx: commands.Context, error: commands.CommandError
    ) -> None:
        """Handle common errors with a friendly embed."""
        if isinstance(error, commands.MissingPermissions):
            embed = discord.Embed(
                title="🚫 Permission Denied",
                description=(
                    "You need the **Manage Messages** permission to sweep the seashells."
                ),
                color=COZY_COLOR,
            )
        elif isinstance(error, commands.BadArgument):
            embed = discord.Embed(
                title="⚠️ Invalid Input",
                description="Please provide a valid number of messages (1‑100).",
                color=COZY_COLOR,
            )
        else:
            embed = discord.Embed(
                title="❗ Unexpected Error",
                description="Something went awry. Please try again later.",
                color=COZY_COLOR,
            )
        await ctx.send(embed=embed, delete_after=10)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(TidySeashellsCog(bot))
