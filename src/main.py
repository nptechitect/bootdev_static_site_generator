import os
import re
import sys
from shutil import copytree, rmtree
from pathlib import Path
from blocknode import markdown_to_html_node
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

def extract_title(markdown: str) -> str:
    if len(markdown) == 0:
        raise ValueError("Invalid markdown supplied")

    matches = re.findall(r"^# .*", markdown)
    if len(matches) == 0:
        raise ValueError("No title can be found")
    elif len(matches) > 1:
        raise ValueError("Markdown should only have 1 heading with a single #")

    return matches[0].replace("# ", "")

def generate_page(base_path: str, from_path: str, template_path: str, dest_path: str) -> None:
    if len(from_path) == 0 or len(template_path) == 0 or len(dest_path) == 0:
        raise ValueError("All paths must contain characters")
    
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    markdown = ""
    with open(from_path, "r") as m:
        markdown = m.read()

    template = ""
    with open(template_path, "r") as t:
        template = t.read()

    html_str = markdown_to_html_node(markdown).to_html()

    title = extract_title(markdown)
    html_contents = template.replace("{{ Title }}", title).replace("{{ Content }}", html_str)

    html_contents = html_contents.replace("href=\"/\"", f"href=\"{base_path}\"").replace("src=\"/\"", f"src=\"{base_path}\"")
    with open(dest_path, "w") as d:
        d.write(html_contents)

def generate_pages(base_path: str, directory: Path, template: Path, dst: Path) -> None:
    if not directory.exists():
        raise FileNotFoundError("Directory is not accessible or does not exist")

    if not template.exists():
        raise FileNotFoundError("Template is not accessible or does not exist")

    if dst.exists() and not dst.is_dir():
        raise ValueError("Destination must be a directory path")

    if not dst.exists():
        os.makedirs(str(dst))

    for item in os.scandir(directory):
        item_path = Path(item)
        if item_path.is_dir():
            generate_pages(base_path, item_path, template, dst.joinpath(item.name))
        else:
            generate_page(base_path, str(item_path), str(template), str(dst.joinpath(item.name.replace(".md", ".html"))))
        

def main():

    # Handle args
    basepath = sys.argv[1]

    # Verify we can execute correctly:
    # Are we in the correct directory
    cwd = Path.cwd()
    print(f"cwd: {cwd}")

    for item in ["src", "docs", "static", "base.txt"]:
        if not cwd.joinpath(item).exists():
            raise RuntimeError("Application must be started from the root")

    public = cwd.joinpath("docs")
    static = cwd.joinpath("static")
    content = cwd.joinpath("content")

    # Start program execution
    print("Initializing...")
    copy_dir(static.name, public.name)
    generate_pages(basepath, content, cwd.joinpath("template.html"), public)
    # generate_page(str(content.joinpath("index.md")), str(cwd.joinpath("template.html")), str(public.joinpath("index.html")))

if __name__ == "__main__":
    main()