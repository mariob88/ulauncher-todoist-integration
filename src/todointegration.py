import logging

logger = logging.getLogger(__name__)

import gi

gi.require_version("Notify", "0.7")
from gi.repository import Notify  # type: ignore
from httpx2 import HTTPStatusError
from todoist_api_python.api import TodoistAPI
from ulauncher.api.client.Extension import Extension
from ulauncher.api.server.ExtensionManifest import ExtensionManifest, read_manifest
from ulauncher.api.server.ExtensionPreferences import ExtensionPreferences
from ulauncher.api.shared.action.RenderResultListAction import RenderResultListAction
from ulauncher.api.shared.action.SetUserQueryAction import SetUserQueryAction
from ulauncher.api.shared.event import (
    ItemEnterEvent,
    KeywordQueryEvent,
)
from ulauncher.api.shared.item.ExtensionResultItem import ExtensionResultItem
from ulauncher.config import EXTENSIONS_DIR

from src.enterevent import ItemEnterEventListener
from src.queryevent import KeywordQueryEventListener


class todointegration(Extension):
    ICON = "images/main_icon.png"

    def __init__(self):
        super().__init__()
        Notify.init("todoist-extension")

        # This block of code is needed because there is some kind of bug in Ulauncher causing that preferences
        # are empty at this point when it is supposed to be called as en event at the start.

        manifest_json = read_manifest("com.github.mariob88.ulauncher-todoist-integration", EXTENSIONS_DIR)
        manifest = ExtensionManifest("com.github.mariob88.ulauncher-todoist-integration", manifest_json)
        preferences = ExtensionPreferences("com.github.mariob88.ulauncher-todoist-integration", manifest).get_dict()
        api_token = preferences.get('todoist_api_token', '')

        if api_token:
            self.td_api = self.check_apikey(api_token)
        else:
            logger.exception("No todoist_api_token configured in preferences.")
            self.td_api = None

        icon_path = "images/main_icon.png"
        self.subscribe(KeywordQueryEvent, KeywordQueryEventListener())
        self.subscribe(ItemEnterEvent, ItemEnterEventListener(self.td_api, icon_path))

    def check_apikey(self, todoist_api_token: str) -> TodoistAPI | None:
        td_api = TodoistAPI(todoist_api_token)
        try:
            _ = td_api.get_tasks(limit=1)
            return td_api
        except HTTPStatusError:
            logger.exception(
                f"There was a problem with the connection to the todo api using {todoist_api_token}:\n"
            )
            return None

    def menu(self) -> RenderResultListAction:
        keyword = self.preferences["kw"]
        items = []

        items.append(
            ExtensionResultItem(
                name="Create task",
                description="Create a new task",
                icon="images/create.png",
                on_enter=SetUserQueryAction(f"{keyword} create"),
            )
        )

        items.append(
            ExtensionResultItem(
                name="List tasks",
                description="List your existing tasks",
                icon="images/list.png",
                on_enter=SetUserQueryAction(f"{keyword} list"),
            )
        )

        items.append(
            ExtensionResultItem(
                name="Update task",
                description="Update an existing task",
                icon="images/update.png",
                on_enter=SetUserQueryAction(f"{keyword} update"),
            )
        )

        items.append(
            ExtensionResultItem(
                name="Close task",
                description="Close an existing task",
                icon="images/close.png",
                on_enter=SetUserQueryAction(f"{keyword} close"),
            )
        )

        items.append(
            ExtensionResultItem(
                name="Reopen task",
                description="Reopen an existing task",
                icon="images/task.png",
                on_enter=SetUserQueryAction(f"{keyword} reopen"),
            )
        )

        items.append(
            ExtensionResultItem(
                name="Delete task",
                description="Delete an existing task",
                icon="images/delete.png",
                on_enter=SetUserQueryAction(f"{keyword} delete"),
            )
        )

        return RenderResultListAction(items)

