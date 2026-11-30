import os
from shutil import copytree, rmtree
from pathlib import Path
from textnode import TextNode, TextType

def empty_dir(target: str | Path, recurse: bool = True) -> bool:
    # Validate inputs
    if type(target) == type(""):
        if len(target) == 0:
            raise ValueError("No valid target supplied")
        p = Path(target).expanduser().resolve()
    else:
        p = target

    if not p.exists():
        raise ValueError("Target is not accessible or does not exist")
    if not p.is_dir():
        raise ValueError("Target is not a directory")

    # Check if it is already empty
    if is_empty_dir(target):
       return True

    # Directory is not empty
    for item in os.listdir(path=str(p)):
        item_path: Path = p.joinpath(item)
        if item_path.is_dir() and not item_path.is_symlink():
            rmtree(str(item_path), ignore_errors=True)
        else:
            item_path.unlink()
        if item_path.exists(): # Validate it was removed as rmtree doesn't return
            raise FileExistsError(f"Unable to remove item: {str(item_path)}")

    return True

def is_empty_dir(target: str | Path) -> bool:
    # Validate inputs
    if type(target) == type(""):
        if len(target) == 0:
            raise ValueError("No valid target supplied")
        p = Path(target).expanduser().resolve()
    else:
        p = target

    if not p.exists():
        raise ValueError("Target is not accessible or does not exist")
    if not p.is_dir():
        raise ValueError("Target is not a directory")

    return len(os.listdir(path=str(p))) == 0

def copy_dir(source: str, destination: str) -> bool:
    # Validate we have source and destination and that they exist
    if len(source) == 0 or len(destination) == 0:
        raise ValueError("Both source and destination are required")
    s_path = Path(source).expanduser().resolve()
    d_path = Path(destination).expanduser().resolve()

    if not s_path.exists():
        raise FileNotFoundError("Source is inaccessible or does not exist")

    if d_path.exists():
        empty_dir(str(d_path))

    d = copytree(str(s_path), str(d_path), dirs_exist_ok=True)

    if sorted(os.listdir(str(s_path))) != sorted(os.listdir(str(d_path))):
        return False
    return True

def main():
    # Verify we can execute correctly:
    # Are we in the correct directory
    cwd = Path.cwd()
    print(f"cwd: {cwd}")

    for item in ["src", "public", "static", "base.txt"]:
        print(f"Verifying root through: {item}")
        if not cwd.joinpath(item).exists():
            raise RuntimeError("Application must be started from the root")

    public = cwd.joinpath("public")
    static = cwd.joinpath("static")

    # Start program execution
    print("Initializing...")
    copy_dir(static.name, public.name)
    print("Creating Text Node...")
    node = TextNode("This is some anchor text", TextType.Link, "https://www.boot.dev")
    print(node)

if __name__ == "__main__":
    main()