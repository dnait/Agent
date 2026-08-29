"""Tools available to the agent: read a file, list files, copy/rename."""

import os
import shutil


def read_file(path: str) -> str:
    """Read a file's contents."""
    path = os.path.expanduser(path)
    print(f"[tool] read_file({path!r})")
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError as e:
        return f"Failed to read: {e}"


def list_files(folder: str) -> list[str]:
    """List all files in a folder (not including subfolders)."""
    folder = os.path.expanduser(folder)
    try:
        result = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
    except OSError as e:
        print(f"[tool] list_files({folder!r}) -> error: {e}")
        return [f"Failed to list: {e}"]
    print(f"[tool] list_files({folder!r}) -> {result}")
    return result


def copy_file(source: str, destination: str) -> str:
    """Copy source (file or folder) to destination."""
    source = os.path.expanduser(source)
    destination = os.path.expanduser(destination)
    try:
        if os.path.isdir(source):
            shutil.copytree(source, destination, dirs_exist_ok=True)
        else:
            os.makedirs(os.path.dirname(destination) or ".", exist_ok=True)
            shutil.copy2(source, destination)
        result = f"Copied {source} to {destination}"
    except OSError as e:
        result = f"Failed to copy: {e}"
    print(f"[tool] copy_file({source!r}, {destination!r}) -> {result}")
    return result
