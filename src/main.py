import sys

from textnode import TextNode, TextType
from move_files import move_to_public, generate_pages_recursive
import os
import shutil

def main() -> None:
    basepath = ""
    if len(sys.argv) == 0:
        basepath = "/"
    else:
        basepath = sys.argv[1]

    print(basepath)

    text = TextNode("This is some anchor text", TextType.LINK, "https://boot.dev")
    print(text)
    docs = "docs/"
    static = "static/"

    if os.path.exists(docs):
        shutil.rmtree(docs)

    os.mkdir(docs)

    move_to_public(static, docs)

    generate_pages_recursive("content", "template.html", "docs", basepath)

main()
