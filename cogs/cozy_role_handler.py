from __future__ import annotations

import discord
from discord.ext import commands
from typing import Dict

class CozyRoleHandler(commands.Cog):
    """Cog for self‑assignable cozy roles."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        # Map friendly role names to their Discord role IDs.
        # Replace the placeholder IDs with the actual IDs from your server.
        self.role_map: Dict[str, int] = {
            "Morning Brew": 111111111111111111,
            "Seaside Dreamer": 222222222222222222,
            "Butterfly Whisperer": 333333333333333333,
        }

    @commands.hybrid_command(
        name="cozy_roles",
        description="Show a list of cozy roles you can claim or remove."
    )
    async def cozy_roles(self, ctx: commands.Context) -> None:
        """Display an embed with a button for each cozy role."""
        embed = discord.Embed(
            title="Cozy Roles",
            description=(
                "Select a role that matches your mood. "
                "Click a button to claim it, or click again to remove it."
            ),
            color=discord.Color(0xC54FB5)
        )
        for role_name in self.role_map:
            embed.add_field(name=role_name, value="\u200b", inline=False)

        view = self._build_role_view()
        await ctx.send(embed=embed, view=view)

    def _build_role_view(self) -> discord.ui.View:
        """Create a persistent view containing a button for each role."""
        view = discord.ui.View(timeout=None)

        for role_name, role_id in self.role_map.items():
            button = discord.ui.Button(label=role_name, style=discord.ButtonStyle.primary)

            async def callback(
                interaction: discord.Interaction,
                role_name: str = role_name,
                role_id: int = role_id,
            ) -> None:
                # Ensure we are inside a guild.
                if interaction.guild is None:
                    await interaction.response.send_message(
                        "Roles can only be assigned inside a server.", ephemeral=True
                    )
                    return

                role = interaction.guild.get_role(role_id)
                if role is None:
                    await interaction.response.send_message(
                        f"⚠️ The role **{role_name}** could not be found.", ephemeral=True
                    )
                    return

                member = interaction.user  # type: ignore[assignment]
                if role in member.roles:
                    await member.remove_roles(role, reason="Cozy role toggle")
                    await interaction.response.send_message(
                        f"🧘‍♀️ Removed **{role_name}** from you.", ephemeral=True
                    )
                else:
                    await member.add_roles(role, reason="Cozy role assignment")
                    await interaction.response.send_message(
                        f"✨ You have been given **{role_name}**! Enjoy the cozy vibes.", 
                        ephemeral=True
                    )

            button.callback = callback
            view.add_item(button)

        return view

    @commands.hybrid_command(
        name="my_cozy_role",
        description="Show which cozy role you currently have."
    )
    async def my_cozy_role(self, ctx: commands.Context) -> None:
        """Tell the user which cozy role(s) they currently possess."""
        if ctx.guild is None:
            await ctx.send("This command works only inside a server.")
            return

        member = ctx.author
        owned = [
            name for name, rid in self.role_map.items()
            if ctx.guild.get_role(rid) in member.roles
        ]

        if owned:
            description = f"You are currently wearing: **{', '.join(owned)}**."
        else:
            description = (
                "You don't have any of the cozy roles yet. "
                "Use `/cozy_roles` to claim one!"
            )

        embed = discord.Embed(
            title="Your Cozy Role",
            description=description,
            color=discord.Color(0xC54FB5)
        )
        await ctx.send(embed=embed)

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(CozyRoleHandler(bot))
