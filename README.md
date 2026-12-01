# Todoist Integration for Ulauncher

A [Ulauncher](https://ulauncher.io/) extension that brings basic task management from [Todoist](https://todoist.com/) directly into your desktop launcher. It lets you list, create, update, close, reopen, and delete tasks without leaving the keyboard.

## Features

- **List open tasks** - Display up to ten open tasks. Pressing Enter on a task copies its ID to the clipboard so it can be reused in other actions.
- **Create a task** - Add a new task with the text you provide.
- **Update a task** - Overwrite the content of an existing task. Requires a task ID and the new text.
- **Close a task** - Mark an open task as completed. Requires a task ID.
- **Reopen a task** - Reopen a previously closed task. Requires a task ID.
- **Delete a task** - Permanently delete an open task. Requires a task ID.

## Requirements

- [Ulauncher](https://ulauncher.io/) API version 2.
- Cairo installed.
- Python GI installed.
- Python 3 with the dependencies listed in `requirements.txt`.
- A Todoist API token. You can generate one by following the [official guide](https://todoist.com/help/articles/find-your-api-token-Jpzx9IIlB).

Install the Python dependency with pip:

```bash
pip install -r requirements.txt
```

## Installation

1. Copy the URL of this repository.
2. Open the **Extensions** tab in the Ulauncher settings.
3. Click **Add extension** and paste the repository URL.
4. Open the extension preferences and provide your Todoist API token. The default keyword is `todo` and can be changed in the same screen.

## Usage

Invoke the extension by typing the configured keyword (for example `todo`) followed by an action:

| Action   | Description                          | Example               |
| -------- | ------------------------------------ | --------------------- |
| `create` | Create a new task                    | `todo create Buy milk`|
| `list`   | List open tasks                      | `todo list`           |
| `update` | Update a task by ID and new text     | `todo update 1234 New text` |
| `close`  | Close a task by ID                   | `todo close 1234`     |
| `reopen` | Reopen a closed task by ID           | `todo reopen 1234`    |
| `delete` | Delete a task by ID                  | `todo delete 1234`    |

Typing only the keyword shows the main menu with all available actions.

Actions are confirmed before they run: after typing the command, the matching result is displayed, and pressing Enter executes the operation against the Todoist API. For `create` and `update`, the window stays open afterwards, so the arguments can still be completed before confirming. For `close`, `reopen`, and `delete`, the window closes once the operation runs.

If the API token is missing or invalid, the extension reports an `API KEY error` result instead of contacting the Todoist API. Correct the token in the extension preferences; it is validated again the next time the extension starts.

## Project Structure

```
main.py               Entry point
manifest.json         Ulauncher extension manifest and preferences
src/
  todointegration.py  Extension setup, API validation, and main menu
  queryevent.py       Keyword query handling and action routing
  enterevent.py       Task operations against the Todoist API
  utils.py            Shared success and error result helpers
images/               Icons used by the extension
```

## Checks

The project is checked with [Ruff](https://docs.astral.sh/ruff/) for linting and formatting, and [mypy](https://mypy-lang.org/) for static type checking. The manifest is validated against `manifest_schema.json` with the `json` command provided by [json-spec](https://pypi.org/project/json-spec/).

```bash
ruff check .
ruff format --check
mypy src/
json validate --schema-file=manifest_schema.json --document-file=manifest.json
```

Static type checking resolves the Ulauncher imports against a local clone of the [Ulauncher](https://github.com/Ulauncher/ulauncher) repository checked out as a sibling directory (`../ulauncher-api`), as configured in `mypy.ini` and `pyrightconfig.json`. Continuous integration runs these checks on every pull request, adding `--follow-imports=skip` to mypy since no sibling checkout is available. Tagged releases (`v*.*.*`) are packaged and published automatically through the release workflow.

## Contributing

Contributions are welcome. Fork the repository, create a feature branch, and open a pull request with the maintainer set as a reviewer.

## Future Work

The following improvements are planned on a best-effort basis. They are documented here so contributors have a clear starting point:

For development:

- Add filters to update, close, reopen, or delete tasks by name.
- Add project management.
- Extend task creation and updates with additional parameters such as due dates and priorities.

For testing:

- Writing unit testing in an *Ulauncher* extension has some limitations, as the need of the application to be installed
in the machine to use its libraries. One way to approach this is to build an image including the installation of the
extension in it and use it in the Github Workflows to test against it. Another much more laborious way is to create a
mock class that simulates the methods used in this *Ulauncher* extension just to run Unit testing. I consider that for
a small and personal project like this, the amount of work that needs to be put in is not worth as I'm trying to
keep the code of this project as humanly done as possible for researching purposes.

## License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.

## Actual use of AI

AI tools were used selectively during the development of this project. The use is disclosed below by phase.

### Design

No AI was used.

### Research

A small amount of AI was used, with a deliberate effort to minimize it.

### Development

No AI was used to write the code.

### Documentation

This documentation was generated with AI using the model ERNIE-5.5-Flash-Preview (free) from the OpenRouter provider.

### Reviewing

AI was used for approximately half of the review effort, to help identify limitations and problems in the code after a manual revision. All identified issues were then fixed manually.
