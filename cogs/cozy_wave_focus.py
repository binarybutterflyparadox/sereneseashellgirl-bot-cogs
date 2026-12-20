from __future__ import annotations

import asyncio
import typing

import discord
from discord.ext import commands


class FocusTimerState:
    __slots__ = ("remaining", "message", "user", "paused", "task", "view")

    def __init__(
        self,
        remaining: int,
        message: discord.Message,
        user: discord.User,
        view: discord.ui.View,
    ) -> None:
        self.remaining: int = remaining
        self.message: discord.Message = message
        self.user: discord.User = user
        self.paused: bool = False
        self.task: asyncio.Task[typing.Any] | None = None
        self.view: discord.ui.View = view


class FocusTimerView(discord.ui.View):
    def __init__(self, cog: "CozyWaveFocus") -> None:
        super().__init__(timeout=None)
        self.cog = cog

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        """Allow only the timer creator to use the buttons."""
        state = self.cog.timers.get(interaction.message.id)
        if state and interaction.user.id == state.user.id:
            return True
        await interaction.response.send_message(
            "This timer belongs to someone else.", ephemeral=True
        )
        return False

    @discord.ui.button(
        label="Pause", style=discord.ButtonStyle.secondary, emoji="⏸️"
    )
    async def pause(
        self, interaction: discord.Interaction, button: discord.ui.Button
    ) -> None:
        state = self.cog.timers.get(interaction.message.id)
        if state and not state.paused:
            state.paused = True
            embed = discord.Embed(
                title="🌊 Gentle Focus Session (Paused)",
                description=self.cog._format_time(state.remaining),
                color=discord.Color(0xC54FB5),
            )
            embed.set_footer(text="Serene Seashell Girl • Take a breath.")
            await interaction.response.edit_message(embed=embed, view=self)

    @discord.ui.button(
        label="Resume", style=discord.ButtonStyle.success, emoji="▶️"
    )
    async def resume(
        self, interaction: discord.Interaction, button: discord.ui.Button
    ) -> None:
        state = self.cog.timers.get(interaction.message.id)
        if state and state.paused:
            state.paused = False
            embed = discord.Embed(
                title="🌊 Gentle Focus Session",
                description=self.cog._format_time(state.remaining),
                color=discord.Color(0xC54FB5),
            )
            embed.set_footer(text="Serene Seashell Girl • Stay calm.")
            await interaction.response.edit_message(embed=embed, view=self)

    @discord.ui.button(
        label="Cancel", style=discord.ButtonStyle.danger, emoji="❌"
    )
    async def cancel(
        self, interaction: discord.Interaction, button: discord.ui.Button
    ) -> None:
        state = self.cog.timers.get(interaction.message.id)
        if state:
            if state.task:
                state.task.cancel()
            embed = discord.Embed(
                title="🌊 Session Cancelled",
                description="Your gentle focus session has been cancelled.",
                color=discord.Color(0xC54FB5),
            )
            embed.set_footer(
                text="Serene Seashell Girl • No worries, start another whenever you like."
            )
            await interaction.response.edit_message(embed=embed, view=None)
            self.cog.timers.pop(interaction.message.id, None)


class CozyWaveFocus(commands.Cog):
    """A calm, ocean‑themed focus timer with pause, resume and cancel controls."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self.timers: dict[int, FocusTimerState] = {}

    @staticmethod
    def _format_time(seconds: int) -> str:
        minutes, secs = divmod(seconds, 60)
        parts = []
        if minutes:
            parts.append(f"{minutes} m")
        if secs or not minutes:
            parts.append(f"{secs} s")
        return f"🕰️ **{' '.join(parts)}** remaining"

    @commands.hybrid_command(
        name="wave_focus",
        description="Start a gentle focus timer with soothing ocean vibes.",
    )
    async def wave_focus(
        self, ctx: commands.Context, minutes: int = 25
    ) -> None:
        if minutes <= 0 or minutes > 180:
            await ctx.send(
                "Please choose a duration between 1 and 180 minutes.", delete_after=10
            )
            return

        total_seconds = minutes * 60
        embed = discord.Embed(
            title="🌊 Gentle Focus Session",
            description=self._format_time(total_seconds),
            color=discord.Color(0xC54FB5),
        )
        embed.set_footer(
            text="Serene Seashell Girl • Stay calm and steady."
        )

        view = FocusTimerView(self)
        message = await ctx.send(embed=embed, view=view)

        state = FocusTimerState(total_seconds, message, ctx.author, view)
        self.timers[message.id] = state
        state.task = asyncio.create_task(self._run_timer(state))

    async def _run_timer(self, state: FocusTimerState) -> None:
        try:
            while state.remaining > 0:
                if state.paused:
                    await asyncio.sleep(1)
                    continue
                await asyncio.sleep(1)
                state.remaining -= 1

                # Update the embed each minute or for the last minute
                if state.remaining % 60 == 0 or state.remaining < 60:
                    embed = discord.Embed(
                        title="🌊 Gentle Focus Session",
                        description=self._format_time(state.remaining),
                        color=discord.Color(0xC54FB5),
                    )
                    embed.set_footer(
                        text="Serene Seashell Girl • Stay calm."
                    )
                    try:
                        await state.message.edit(embed=embed, view=state.view)
                    except discord.HTTPException:
                        pass

            # Timer finished
            embed = discord.Embed(
                title="🌊 Session Complete",
                description="Your gentle focus session has drifted to shore. Well done! 🌟",
                color=discord.Color(0xC54FB5),
            )
            embed.set_footer(text="Serene Seashell Girl • Take a deep breath.")
            await state.message.edit(embed=embed, view=None)
        except asyncio.CancelledError:
            # Handled by the cancel button; just exit silently.
            pass
        finally:
            self.timers.pop(state.message.id, None)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(CozyWaveFocus(bot))
