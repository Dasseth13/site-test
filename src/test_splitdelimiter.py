import unittest
from textnode import TextNode, TextType
from split_delimiter import split_nodes_delimiter, split_nodes_link, split_nodes_image, text_to_textnodes
from extract_block_markdown import markdown_to_blocks
from blocktype import BlockType, block_to_block_type


class TestSplitDelimiter(unittest.TestCase):
    def test_split_bold(self):
        node1 = [TextNode("This is a **test** node", TextType.TEXT)]
        node2 = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("test", TextType.BOLD),
            TextNode(" node", TextType.TEXT),
        ]
        self.assertEqual(split_nodes_delimiter(node1, "**", TextType.BOLD), node2)

    def test_split_code(self):
        node1 = [TextNode("This is a `test` node", TextType.TEXT)]
        node2 = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("test", TextType.CODE),
            TextNode(" node", TextType.TEXT),
        ]
        self.assertEqual(split_nodes_delimiter(node1, "`", TextType.CODE), node2)

    def test_split_italic(self):
        node1 = [TextNode("This is a _test_ node", TextType.TEXT)]
        node2 = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("test", TextType.ITALIC),
            TextNode(" node", TextType.TEXT),
        ]
        self.assertEqual(split_nodes_delimiter(node1, "_", TextType.ITALIC), node2)


    def test_split_multiple_in_list(self):
        node1 = TextNode("This **is** a test node", TextType.TEXT)
        node2 = TextNode("This is **also** a test node", TextType.TEXT)
        nodes1 = [node1, node2]
        nodes2 = [
            TextNode("This ", TextType.TEXT),
            TextNode("is", TextType.BOLD),
            TextNode(" a test node", TextType.TEXT),
            TextNode("This is ", TextType.TEXT),
            TextNode("also", TextType.BOLD),
            TextNode(" a test node", TextType.TEXT),
        ]
        self.assertEqual(split_nodes_delimiter(nodes1, "**", TextType.BOLD), nodes2)

    def test_multiple_splits_in_string(self):
        nodes1 = [TextNode("**This** has **multiple** nodes", TextType.TEXT)]
        nodes2 = [
            TextNode("This", TextType.BOLD),
            TextNode(" has ", TextType.TEXT),
            TextNode("multiple", TextType.BOLD),
            TextNode(" nodes", TextType.TEXT),
        ]
        self.assertEqual(split_nodes_delimiter(nodes1, "**", TextType.BOLD), nodes2)

    def test_split_links(self):
        nodes1 = [TextNode("This is text with a link [to boot dev](https://www.boot.dev)", TextType.TEXT)]
        nodes2 = [
            TextNode("This is text with a link ", TextType.TEXT),
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
        ]
        testnodes = split_nodes_link(nodes1)
        self.assertListEqual(testnodes, nodes2)

    def test_multiple_split_links(self):
        nodes1 = [TextNode("This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT)]
        nodes2 = [
            TextNode("This is text with a link ", TextType.TEXT),
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            TextNode(" and ", TextType.TEXT),
            TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev")
        ]
        testnodes = split_nodes_link(nodes1)
        self.assertListEqual(testnodes, nodes2)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_muliple_link_splits(self):
        node1 = TextNode("This is text with a link [to boot dev](https://www.boot.dev)", TextType.TEXT)
        node2 = TextNode("This is also text with a link [to youtube](https://www.youtube.com/@bootdotdev), isn't this fun?", TextType.TEXT)
        new_nodes = split_nodes_link([node1, node2])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode("This is also text with a link ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
                TextNode(", isn't this fun?", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_muliple_image_splits(self):
        node1 = TextNode("This is text with an image ![image](https://i.imgur.com/zjjcJKZ.png)", TextType.TEXT)
        node2 = TextNode("This is also text with an image ![second image](https://i.imgur.com/3elNhQu.png), isn't this fun?", TextType.TEXT)
        new_nodes = split_nodes_image([node1, node2])
        self.assertListEqual(
            [
                TextNode("This is text with an image ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode("This is also text with an image ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
                TextNode(", isn't this fun?", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_text_to_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        text_nodes = text_to_textnodes(text)
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            text_nodes
        )

    def test_markdown_to_blocks(self):
            md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
    """
            blocks = markdown_to_blocks(md)
            self.assertEqual(
                blocks,
                [
                    "This is **bolded** paragraph",
                    "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                    "- This is a list\n- with items",
                ],
            )

    def test_header(self):
        md = "### This is a **bolded** paragraph"
        self.assertEqual(block_to_block_type(md), BlockType.HEADING)


    def test_unordered_list(self):
        md = """- This is a list
- With unordered items"""
        self.assertEqual(block_to_block_type(md), BlockType.UNORDERED_LIST)

    def test_ordered_list(self):
        md = """1. This is a list
2. With ordered items"""
        self.assertEqual(block_to_block_type(md), BlockType.ORDERED_LIST)

    def test_code_block(self):
        md = """```
        This is a code block.  It does not matter what I do as long as it is in this format.```"""
        self.assertEqual(block_to_block_type(md), BlockType.CODE)

    def test_quotes(self):
        md = """>Be meboo
> coding
>wow this is easy
>not"""
        self.assertEqual(block_to_block_type(md), BlockType.QUOTE)
