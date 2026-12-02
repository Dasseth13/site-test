from typing_extensions import final

from blocktype import BlockType
from htmlnode import HTMLNode
from split_delimiter import text_to_textnodes
from src.leafnode import LeafNode
from src.parentnode import ParentNode
from textnode import TextNode, TextType, text_node_to_html_node

def header_to_text(block: str) -> tuple[str, int]:
    hash_counter: int = 0
    while block[hash_counter] == '#':
        hash_counter += 1

    new_block = block.strip('#')
    final_block = new_block.strip()
    return (final_block, hash_counter)

def paragraph_to_text(block: str) -> str:
    new_block = block.replace("\n", ' ')
    return new_block

def quote_to_text(block: str) -> str:
    lines = block.split("\n")
    for i in range(len(lines)):
        lines[i] = lines[i].strip(">")
        lines[i] = lines[i].strip()

    final = "\n".join(lines)
    return final

def code_to_text(block: str) -> str:
    new_block = block.strip("`")
    final_block = new_block[1:]
    return final_block

def ordered_list_to_text(block: str) -> str:
    lines = block.split("\n")
    for i in range(len(lines)):
        lines[i] = lines[i][3:]

    final = "\n".join(lines)
    return final

def unordered_list_to_text(block: str) -> str:
    lines = block.split("\n")
    for i in range(len(lines)):
        lines[i] = lines[i][2:]

    final = "\n".join(lines)
    return final

def block_to_html_node(block: str, type: BlockType) -> ParentNode:
    match type:
        case BlockType.PARAGRAPH:
            raw_block = paragraph_to_text(block)
            children_nodes = text_to_children(raw_block)
            return ParentNode(tag="p", children=children_nodes)

        case BlockType.HEADING:
            raw_block, hash_counter = header_to_text(block)
            return ParentNode(tag=f"h{hash_counter}", children=text_to_children(raw_block))

        case BlockType.QUOTE:
            raw_block = quote_to_text(block)
            return ParentNode(tag="blockquote", children=text_to_children(raw_block))

        case BlockType.CODE:
            raw_block = code_to_text(block)
            code = ParentNode(tag="code", children=[text_node_to_html_node(TextNode(raw_block, TextType.TEXT))])
            return ParentNode(tag="pre", children=[code])

        case BlockType.UNORDERED_LIST:
            raw_block = unordered_list_to_text(block)
            child_nodes: list[LeafNode] = []
            lines = raw_block.split("\n")
            for line in lines:
                child_nodes.append(ParentNode(tag="li", children=text_to_children(line)))

            return ParentNode(tag="ul", children=child_nodes)

        case BlockType.ORDERED_LIST:
            raw_block = ordered_list_to_text(block)
            child_nodes: list[LeafNode] = []
            lines = raw_block.split("\n")
            for line in lines:
                child_nodes.append(ParentNode(tag="li", children=text_to_children(line)))

            return ParentNode(tag="ol", children=child_nodes)

        case default:
            return HTMLNode()

def text_to_children(text) -> list[LeafNode]:
    nodes = text_to_textnodes(text)
    html_nodes: list[LeafNode] = []
    for node in nodes:
        html_nodes.append(text_node_to_html_node(node))

    return html_nodes
