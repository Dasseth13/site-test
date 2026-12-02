import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_tag_equal(self):
        node = HTMLNode("p")
        node2 = HTMLNode("p")
        self.assertEqual(node, node2)

    def test_props_inequal(self):
        node = HTMLNode(props={"href": "https//www.google.com", "target": "_blank"})
        node2 = HTMLNode(props={"image": "clown.jpg", "div": "div"})
        print(node.props_to_html())
        print(node2.props_to_html())
        self.assertNotEqual(node, node2)

    def test_tag_none(self):
        node = HTMLNode()
        node2 = HTMLNode(tag=None)
        self.assertEqual(node, node2)

if __name__ == "main":
    unittest.main()
