import logging

logger = logging.getLogger(__name__)

import gi

gi.require_version("Notify", "0.7")
from gi.repository import Notify  # type: ignore
from todoist_api_python.api import TodoistAPI
from ulauncher.api.client.EventListener import EventListener
from ulauncher.api.shared.action.CopyToClipboardAction import CopyToClipboardAction
from ulauncher.api.shared.action.HideWindowAction import HideWindowAction
from ulauncher.api.shared.action.RenderResultListAction import RenderResultListAction
from ulauncher.api.shared.item.ExtensionResultItem import ExtensionResultItem

from utils import error_ulauncher, success_ulauncher


class ItemEnterEventListener(EventListener):
    def __init__(self, td_api: TodoistAPI | None, icon_path: str):
        self.td_api = td_api
        self.icon_path = icon_path

    def on_event(self, event, extension):  # type: ignore[override]

        data = event.get_data()
        query = data["query"][0] or ""
        action = data["action"]

        if (not query) and (action != "list"):
            return RenderResultListAction(
                [
                    ExtensionResultItem(
                        name="Missing information",
                        description=f"Missing information to perform the operation {action}.",
                        icon="images/error.png",
                        on_enter=HideWindowAction(),
                    )
                ]
            )

        if (self.td_api) is None:
            return RenderResultListAction(
                [
                    ExtensionResultItem(
                        name="API KEY error",
                        description="API key not valid",
                        icon="images/error.png",
                        on_enter=HideWindowAction(),
                    )
                ]
            )

        elif action == "create":
            return self.create_task(self.td_api, query, self.icon_path, action)

        elif action == "list":
            return self.list_tasks(self.td_api, action)

        elif action == "update":
            try:
                id, text = query.split(maxsplit=1)
            except ValueError:
                return RenderResultListAction(
                    [
                        ExtensionResultItem(
                            name="Missing argument",
                            description="Missing text for the update of the Task",
                            icon="images/error.png",
                            on_enter=HideWindowAction(),
                        )
                    ]
                )

            return self.update_task(self.td_api, id, text, self.icon_path, action)

        elif action == "close":
            return self.close_task(self.td_api, query, self.icon_path, action)

        elif action == "reopen":
            return self.reopen_task(self.td_api, query, self.icon_path, action)

        elif action == "delete":
            return self.delete_task(self.td_api, query, self.icon_path, action)

        else:
            return RenderResultListAction(
                [
                    ExtensionResultItem(
                        name="No action",
                        description="Write a valid action",
                        icon="images/error.png",
                        on_enter=HideWindowAction(),
                    )
                ]
            )

    def create_task(
        self, td_api: TodoistAPI, text: str, icon_path: str, action: str
    ) -> RenderResultListAction:
        task = None
        task_id = None
        desc = None

        try:
            task = td_api.add_task(content=text)
            task_id = task.id

            Notify.Notification.new(
                "New task created with ID " + task_id,
                "Created task: " + text,
                icon_path,
            ).show()
            return success_ulauncher()

        except Exception as e:
            desc = (
                f"Action: {action}. Task: {task_id}. {type(e).__name__}: {e!s}"
                if task_id
                else f"Action: {action}. {type(e).__name__}: {e!s}"
            )
            logger.exception(desc)
            return error_ulauncher(desc)

    def list_tasks(self, td_api: TodoistAPI, action: str) -> RenderResultListAction:
        items = []
        try:
            tasks_iterator = td_api.get_tasks(limit=10)

            for t in next(tasks_iterator):
                items.append(
                    ExtensionResultItem(
                        name=t.content,
                        description="Task id " + t.id,
                        icon="images/task.png",
                        on_enter=CopyToClipboardAction(t.id),
                    )
                )

            return RenderResultListAction(items)

        except Exception as e:
            desc = f"Action: {action}. {type(e).__name__}: {e!s}"
            logger.exception(desc)
            return error_ulauncher(desc)

    def update_task(
        self, td_api: TodoistAPI, task_id: str, text: str, icon_path: str, action: str
    ) -> RenderResultListAction:
        task = None
        try:
            task = td_api.update_task(task_id=task_id, content=text)
            task_id = task.id

            Notify.Notification.new(
                "Updated task with ID " + task_id, "New content: " + text, icon_path
            ).show()
            return success_ulauncher()

        except Exception as e:
            desc = (
                f"Action: {action}. Task: {task_id}. {type(e).__name__}: {e!s}"
                if task_id
                else f"Action: {action}. {type(e).__name__}: {e!s}"
            )
            logger.exception(desc)
            return error_ulauncher(desc)

    def close_task(
        self, td_api: TodoistAPI, task_id: str, icon_path: str, action: str
    ) -> RenderResultListAction:
        try:
            td_api.complete_task(task_id=task_id)

            Notify.Notification.new(
                "Closed task", "Closed task with ID: " + task_id, icon_path
            ).show()
            return success_ulauncher()

        except Exception as e:
            desc = (
                f"Action: {action}. Task: {task_id}. {type(e).__name__}: {e!s}"
                if task_id
                else f"Action: {action}. {type(e).__name__}: {e!s}"
            )
            logger.exception(desc)
            return error_ulauncher(desc)

    def reopen_task(
        self, td_api: TodoistAPI, task_id: str, icon_path: str, action: str
    ) -> RenderResultListAction:
        try:
            td_api.uncomplete_task(task_id=task_id)

            Notify.Notification.new(
                "Reopened task", "Reopened task with ID: " + task_id, icon_path
            ).show()
            return success_ulauncher()

        except Exception as e:
            desc = (
                f"Action: {action}. Task: {task_id}. {type(e).__name__}: {e!s}"
                if task_id
                else f"Action: {action}. {type(e).__name__}: {e!s}"
            )
            logger.exception(desc)
            return error_ulauncher(desc)

    def delete_task(
        self, td_api: TodoistAPI, task_id: str, icon_path: str, action: str
    ) -> RenderResultListAction:
        try:
            td_api.delete_task(task_id=task_id)

            Notify.Notification.new(
                "Task deleted", "Deleted task with ID: " + task_id, icon_path
            ).show()
            return success_ulauncher()

        except Exception as e:
            desc = (
                f"Action: {action}. Task: {task_id}. {type(e).__name__}: {e!s}"
                if task_id
                else f"Action: {action}. {type(e).__name__}: {e!s}"
            )
            logger.exception(desc)
            return error_ulauncher(desc)
