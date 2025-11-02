from nextcord.ext.commands import Cog
from nextcord import Interaction
from bot.models import Bot, new_slash_command


class __TestCog(Cog):
    def __init__(self, bot: Bot):
        self.bot = bot

    @Cog.listener()
    async def on_ready(self) -> None:
        print(f"cog {self.__class__.__name__} loaded")

    @new_slash_command(dm_permission=True, integration_types=[1])
    async def say(self, inter: Interaction[Bot], msg: str):
        """Powiedz cos."""

        await inter.send(msg)


def register_test_cog(bot: Bot) -> None:
    bot.add_cog(__TestCog(bot))
