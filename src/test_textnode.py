import unittest
from textnode import TextNode, TextType, text_node_to_html_node
from leafnode import LeafNode

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a test node", TextType.BOLD)
        node2 = TextNode("This is a test node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_text_ineq(self):
        node = TextNode("This is a test node", TextType.BOLD)
        node2 = TextNode("This is NOT a test node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_type_ineq(self):
        node = TextNode("This is a test node", TextType.BOLD)
        node2 = TextNode("This is a test node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_none_url(self):
        node = TextNode("This is a test node", TextType.BOLD)
        node2 = TextNode("This is a test node", TextType.BOLD, None)
        self.assertEqual(node, node2)

    def test_url_ineq(self):
        node = TextNode("This is a test node", TextType.BOLD, "https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        node2 = TextNode("This is a test node", TextType.BOLD, "https://www.google.com")
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

if __name__ == "__main__":
    unittest.main()
