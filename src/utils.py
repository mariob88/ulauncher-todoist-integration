from ulauncher.api.shared.action.HideWindowAction import HideWindowAction
from ulauncher.api.shared.action.RenderResultListAction import RenderResultListAction
from ulauncher.api.shared.item.ExtensionResultItem import ExtensionResultItem


def error_ulauncher(desc: str) -> RenderResultListAction:

    return RenderResultListAction(
        [
            ExtensionResultItem(
                name="Something went wrong",
                description=desc,
                icon="images/error.png",
                on_enter=HideWindowAction(),
            )
        ]
    )


def success_ulauncher() -> RenderResultListAction:
    return RenderResultListAction(
        [
            ExtensionResultItem(
                name="Success",
                description="Operation perform successfully.",
                icon="images/main_icon.png",
                on_enter=HideWindowAction(),
            )
        ]
    )
