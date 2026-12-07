import json
import os
from tkinter import filedialog, messagebox


_user_data_directory = None


def _config_file_path():
    app_data = os.environ.get("LOCALAPPDATA")
    if not app_data:
        app_data = os.path.join(os.path.expanduser("~"), "AppData", "Local")
    return os.path.join(app_data, "OptiFlow", "user_data.json")


def initialize_user_data_directory(root, directory_picker=None):
    """Load or prompt for the directory used for screenshots and local records."""
    global _user_data_directory

    config_path = _config_file_path()
    if os.path.isfile(config_path):
        try:
            with open(config_path, "r", encoding="utf-8") as config_file:
                configured_directory = json.load(config_file).get("directory")
        except (OSError, ValueError, AttributeError) as error:
            messagebox.showwarning(
                "Choose data folder",
                f"Could not read the saved data-folder setting:\n{error}\n\n"
                "Please choose a folder again.",
                parent=root,
            )
        else:
            if isinstance(configured_directory, str) and os.path.isdir(configured_directory):
                _user_data_directory = os.path.abspath(configured_directory)
                return True
            messagebox.showinfo(
                "Choose data folder",
                "The saved data folder is unavailable. Please choose a new folder.",
                parent=root,
            )

    if directory_picker is None:
        directory_picker = filedialog.askdirectory
    selected_directory = directory_picker(
        parent=root,
        title="Choose where OptiFlow stores screenshots and local records",
        initialdir=os.path.expanduser("~/Documents"),
        mustexist=False,
    )
    if not selected_directory:
        return False

    selected_directory = os.path.abspath(os.path.expanduser(selected_directory))
    try:
        os.makedirs(os.path.join(selected_directory, "screenshots", "accidents"), exist_ok=True)
        os.makedirs(os.path.join(selected_directory, "screenshots", "violations"), exist_ok=True)
        os.makedirs(os.path.join(selected_directory, "attachments", "reports"), exist_ok=True)
        os.makedirs(os.path.dirname(config_path), exist_ok=True)
        with open(config_path, "w", encoding="utf-8") as config_file:
            json.dump({"directory": selected_directory}, config_file, indent=2)
    except OSError as error:
        messagebox.showerror(
            "Could not use data folder",
            f"OptiFlow could not create or save to the selected folder:\n{error}",
            parent=root,
        )
        return False

    _user_data_directory = selected_directory
    return True


def get_user_data_path(*parts):
    """Return a path inside the selected user data folder, creating its parent."""
    if _user_data_directory is None:
        raise RuntimeError("The OptiFlow data folder has not been selected.")

    path = os.path.join(_user_data_directory, *parts)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    return path
