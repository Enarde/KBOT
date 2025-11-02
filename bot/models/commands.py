from typing import Optional, Dict, Union, Iterable, Callable
from nextcord import ClientCog
from nextcord.enums import Locale
from nextcord.application_command import (
    SlashApplicationCommand,
    BaseApplicationCommand,
    MessageApplicationCommand,
)
from nextcord.utils import MISSING
from nextcord.permissions import Permissions


class SlashCommand(SlashApplicationCommand):
    def __init__(
        self,
        name: Optional[str] = None,
        description: Optional[str] = None,
        *,
        name_localizations: Optional[Dict[Union[Locale, str], str]] = None,
        description_localizations: Optional[Dict[Union[Locale, str], str]] = None,
        callback: Optional[Callable] = None,
        guild_ids: Optional[Iterable[int]] = None,
        dm_permission: Optional[bool] = None,
        default_member_permissions: Optional[Union[Permissions, int]] = None,
        nsfw: bool = False,
        parent_cog: Optional[ClientCog] = None,
        force_global: bool = False,
        contexts: Optional[Iterable[int]] = None,
        integration_types: Optional[Iterable[int]] = None,
    ) -> None:
        super().__init__(
            name=name,
            description=description,
            name_localizations=name_localizations,
            description_localizations=description_localizations,
            callback=callback,
            guild_ids=guild_ids,
            dm_permission=dm_permission,
            default_member_permissions=default_member_permissions,
            nsfw=nsfw,
            parent_cog=parent_cog,
            force_global=force_global,
        )
        self.contexts = contexts
        self.integration_types = integration_types

    def get_payload(self, guild_id: Optional[int]):
        ret = super().get_payload(guild_id)
        dms = ret.pop("dm_permission")
        if self.contexts is not None:
            ret["contexts"] = self.contexts
        else:
            if dms:
                ret["contexts"] = [0, 1, 2]
            else:
                ret["contexts"] = [0]
        if self.integration_types is not None:
            ret["integration_types"] = self.integration_types
        return ret


class MessageCommand(MessageApplicationCommand):
    def __init__(
        self,
        name: Optional[str] = None,
        *,
        name_localizations: Optional[Dict[Union[Locale, str], str]] = None,
        callback: Optional[Callable] = None,
        guild_ids: Optional[Iterable[int]] = None,
        dm_permission: Optional[bool] = None,
        default_member_permissions: Optional[Union[Permissions, int]] = None,
        nsfw: bool = False,
        parent_cog: Optional[ClientCog] = None,
        force_global: bool = False,
        contexts: Optional[Iterable[int]] = None,
        integration_types: Optional[Iterable[int]] = None,
    ) -> None:
        super().__init__(
            name=name,
            name_localizations=name_localizations,
            callback=callback,
            guild_ids=guild_ids,
            dm_permission=dm_permission,
            default_member_permissions=default_member_permissions,
            nsfw=nsfw,
            parent_cog=parent_cog,
            force_global=force_global,
        )
        self.contexts = contexts
        self.integration_types = integration_types

    def get_payload(self, guild_id: Optional[int]):
        ret = super().get_payload(guild_id)
        dms = ret.pop("dm_permission")
        if self.contexts is not None:
            ret["contexts"] = self.contexts
        else:
            if dms:
                ret["contexts"] = [0, 1, 2]
            else:
                ret["contexts"] = [0]
        if self.integration_types is not None:
            ret["integration_types"] = self.integration_types
        return ret


def new_slash_command(
    name: Optional[str] = None,
    description: Optional[str] = None,
    *,
    name_localizations: Optional[Dict[Union[Locale, str], str]] = None,
    description_localizations: Optional[Dict[Union[Locale, str], str]] = None,
    guild_ids: Optional[Iterable[int]] = MISSING,
    dm_permission: Optional[bool] = None,
    default_member_permissions: Optional[Union[Permissions, int]] = None,
    nsfw: bool = False,
    force_global: bool = False,
    contexts: Optional[Iterable[int]] = None,
    integration_types: Optional[Iterable[int]] = None,
):
    """Creates a Slash application command from the decorated function.
    Used inside :class:`ClientCog`'s or something that subclasses it.

    Parameters
    ----------
    name: :class:`str`
        Name of the command that users will see. If not set, it defaults to the name of the callback.
    description: :class:`str`
        Description of the command that users will see. If not specified, the docstring will be used.
        If no docstring is found for the command callback, it defaults to "No description provided".
    name_localizations: Dict[Union[:class:`Locale`, :class:`str`], :class:`str`]
        Name(s) of the command for users of specific locales. The locale code should be the key, with the localized
        name as the value.
    description_localizations: Dict[Union[:class:`Locale`, :class:`str`], :class:`str`]
        Description(s) of the subcommand for users of specific locales. The locale code should be the key, with the
        localized description as the value.
    guild_ids: Optional[Iterable[:class:`int`]]
        IDs of :class:`Guild`'s to add this command to. If not passed and :attr:`Client.default_guild_ids` is
        set, then those default guild ids will be used instead. If both of those are unset, then the command will
        be a global command.
    dm_permission: :class:`bool`
        If the command should be usable in DMs or not. Setting to ``False`` will disable the command from being
        usable in DMs. Only for global commands, but will not error on guild.
    default_member_permissions: Optional[Union[:class:`Permissions`, :class:`int`]]
        Permission(s) required to use the command. Inputting ``8`` or ``Permissions(administrator=True)`` for
        example will only allow Administrators to use the command. If set to 0, nobody will be able to use it by
        default. Server owners CAN override the permission requirements.
    nsfw: :class:`bool`
        Whether the command can only be used in age-restricted channels. Defaults to ``False``.

        .. note::

            Due to a discord limitation, this can only be set for the parent command in case of a subcommand.

        .. versionadded:: 2.4
    force_global: :class:`bool`
        If True, will force this command to register as a global command, even if ``guild_ids`` is set. Will still
        register to guilds. Has no effect if ``guild_ids`` are never set or added to.
    """

    def decorator(func: Callable) -> SlashCommand:
        if isinstance(func, BaseApplicationCommand):
            raise TypeError("Callback is already an application command.")

        app_cmd = SlashCommand(
            callback=func,
            name=name,
            name_localizations=name_localizations,
            description=description,
            description_localizations=description_localizations,
            guild_ids=guild_ids,
            dm_permission=dm_permission,
            default_member_permissions=default_member_permissions,
            nsfw=nsfw,
            force_global=force_global,
            contexts=contexts,
            integration_types=integration_types,
        )
        return app_cmd

    return decorator


def new_message_command(
    name: Optional[str] = None,
    *,
    name_localizations: Optional[Dict[Union[Locale, str], str]] = None,
    guild_ids: Optional[Iterable[int]] = MISSING,
    dm_permission: Optional[bool] = None,
    default_member_permissions: Optional[Union[Permissions, int]] = None,
    nsfw: bool = False,
    force_global: bool = False,
    contexts: Optional[Iterable[int]] = None,
    integration_types: Optional[Iterable[int]] = None,
):
    """Creates a Message context command from the decorated function.
    Used inside :class:`ClientCog`'s or something that subclasses it.

    Parameters
    ----------
    name: :class:`str`
        Name of the command that users will see. If not set, it defaults to the name of the callback.
    name_localizations: Dict[Union[:class:`Locale`, :class:`str`], :class:`str`]
        Name(s) of the command for users of specific locales. The locale code should be the key, with the localized
        name as the value
    guild_ids: Optional[Iterable[:class:`int`]]
        IDs of :class:`Guild`'s to add this command to. If not passed and :attr:`Client.default_guild_ids` is
        set, then those default guild ids will be used instead. If both of those are unset, then the command will
        be a global command.
    dm_permission: :class:`bool`
        If the command should be usable in DMs or not. Setting to ``False`` will disable the command from being
        usable in DMs. Only for global commands, but will not error on guild.
    default_member_permissions: Optional[Union[:class:`Permissions`, :class:`int`]]
        Permission(s) required to use the command. Inputting ``8`` or ``Permissions(administrator=True)`` for
        example will only allow Administrators to use the command. If set to 0, nobody will be able to use it by
        default. Server owners CAN override the permission requirements.
    nsfw: :class:`bool`
        Whether the command can only be used in age-restricted channels. Defaults to ``False``.

        .. versionadded:: 2.4
    force_global: :class:`bool`
        If True, will force this command to register as a global command, even if ``guild_ids`` is set. Will still
        register to guilds. Has no effect if ``guild_ids`` are never set or added to.
    """

    def decorator(func: Callable) -> MessageApplicationCommand:
        if isinstance(func, BaseApplicationCommand):
            raise TypeError("Callback is already an application command.")

        app_cmd = MessageCommand(
            callback=func,
            name=name,
            name_localizations=name_localizations,
            guild_ids=guild_ids,
            dm_permission=dm_permission,
            default_member_permissions=default_member_permissions,
            nsfw=nsfw,
            force_global=force_global,
            contexts=contexts,
            integration_types=integration_types,
        )
        return app_cmd

    return decorator
