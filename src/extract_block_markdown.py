from htmlnode import HTMLNode
from blocktype import block_to_block_type
from block_to_html_helpers import block_to_html_node
from parentnode import ParentNode

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")

    if "" in blocks:
        blocks.remove("")

    for i in range(len(blocks)):
        blocks[i] = blocks[i].strip()

    return blocks

def markdown_to_html_node(markdown: str) -> ParentNode:
    blocks = markdown_to_blocks(markdown)

    all_nodes: list[ParentNode]  = []
    for block in blocks:
        block_type = block_to_block_type(block)
        html_block = block_to_html_node(block, block_type)
        all_nodes.append(html_block)

    return ParentNode(tag="div", children=all_nodes)

def extract_header(markdown: str) -> str:
    if markdown[0:2] == "# ":
        blocks = markdown.split("\n")
        header_block = blocks[0]
        header_block = header_block.strip("#")
        header_block = header_block.strip()
        return header_block

    raise ValueError("header not found")
