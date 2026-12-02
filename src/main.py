from textnode import TextNode, TextType
from move_files import move_to_public, generate_pages_recursive
import os
import shutil

def main() -> None:
    text = TextNode("This is some anchor text", TextType.LINK, "https://boot.dev")
    print(text)
    public = "public/"
    static = "static/"

    if os.path.exists(public):
        shutil.rmtree(public)

    os.mkdir(public)

    move_to_public(static, public)

    generate_pages_recursive("content", "template.html", "public")

main()
