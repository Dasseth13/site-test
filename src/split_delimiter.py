from textnode import TextNode, TextType
from extract_markdown import extract_markdown_images, extract_markdown_links

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes: list[TextNode] = []

    for node in old_nodes:
        if(node.text_type != TextType.TEXT):
            new_nodes.append(node)
            continue

        split_text = node.text.split(delimiter)
        if len(split_text) == 1:
            new_nodes.append(node)
            continue


        new_node : list[TextNode] = []

        for i in range(len(split_text)):
            if node.text[0] == delimiter[0]:
                if i == 0:
                    continue
                elif i % 2 == 0:
                    new_node.append(TextNode(split_text[i], TextType.TEXT))
                else:
                    new_node.append(TextNode(split_text[i], text_type))


            else:
                if i % 2 == 0:
                    new_node.append(TextNode(split_text[i], TextType.TEXT))
                else:
                    new_node.append(TextNode(split_text[i], text_type))

        new_nodes.extend(new_node)

    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        matches = extract_markdown_images(text)
        if len(matches) == 0:
            new_nodes.append(node)
            continue

        for match in matches:
            sections = text.split(f"![{match[0]}]({match[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(
                TextNode(
                    match[0],
                    TextType.IMAGE,
                    match[1],
                )
            )
            text = sections[1]

        if text != "":
            new_nodes.append(TextNode(text, TextType.TEXT))

    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        text = node.text
        matches = extract_markdown_links(text)
        if len(matches) == 0:
            new_nodes.append(node)
            continue

        for match in matches:
            sections = text.split(f"[{match[0]}]({match[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(
                TextNode(
                    match[0],
                    TextType.LINK,
                    match[1],
                )
            )
            text = sections[1]

        if text != "":
            new_nodes.append(TextNode(text, TextType.TEXT))

    return new_nodes

def text_to_textnodes(text: str) -> list[TextNode]:
    text_node = TextNode(text, TextType.TEXT)
    bold = split_nodes_delimiter([text_node], "**", TextType.BOLD)
    italic = split_nodes_delimiter(bold, "_", TextType.ITALIC)
    code = split_nodes_delimiter(italic, "`", TextType.CODE)
    images = split_nodes_image(code)
    final = split_nodes_link(images)

    return final
