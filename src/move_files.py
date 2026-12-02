import os
import shutil

from typing_extensions import final
from extract_block_markdown import markdown_to_html_node, extract_header
from pathlib import Path

def move_to_public(src: str, dest: str) -> None:
    public = dest
    static = src

    if os.path.exists(static):
        dirs = os.listdir(path=static)
        for dir in dirs:
            print(dir)
            new = os.path.join(static, dir)
            if os.path.isfile(new):
                shutil.copy(new, public)
            else:
                new_pub = os.path.join(public, dir)
                if not os.path.exists(new_pub):
                    os.mkdir(new_pub)
                print(new)
                move_to_public(new, new_pub)

def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r") as file:
        from_content = file.read()

    with open(template_path, "r") as file:
        template_content = file.read()

    from_html = markdown_to_html_node(from_content).to_html()
    title = extract_header(from_content)

    new_content1 = template_content.replace("{{ Title }}", title)
    new_content2 = new_content1.replace("{{ Content }}", from_html)
    new_content3 = new_content2.replace('href="/', f'href="/{basepath}')
    final_content = new_content3.replace('src="/', f'src="{basepath}')

    split_path = dest_path.split("/")
    path_without_file = '/'.join(split_path[:-1])

    if not os.path.exists(path_without_file):
        os.mkdir(path_without_file)

    with open(dest_path, "x") as file:
        file.write(final_content)


def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str) -> None:
    if os.path.isdir(dir_path_content):
        content = os.listdir(dir_path_content)

        for item in content:
            path = os.path.join(dir_path_content, item)
            if os.path.isfile(path) and path[-3:] == ".md":
                new_dest = os.path.join(dest_dir_path, item)
                test_path = Path(new_dest)
                final_path = test_path.with_suffix(".html")
                generate_page(path, template_path, str(final_path), basepath)
            else:
                new_content_path = os.path.join(dir_path_content, item)
                new_dest_path = os.path.join(dest_dir_path, item)
                if not os.path.exists(new_dest_path):
                    os.mkdir(new_dest_path)

                generate_pages_recursive(new_content_path, template_path, new_dest_path, basepath)
