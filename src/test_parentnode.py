import unittest
from parentnode import ParentNode
from leafnode import LeafNode

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_multiple_parents(self):
        child_node1 = LeafNode("p", "child1")
        child_node2 = LeafNode("b", "child2")
        parent_node = ParentNode("span", [child_node1, child_node2])
        self.assertEqual(
            parent_node.to_html(),
            "<span><p>child1</p><b>child2</b></span>"
        )

    def test_no_children(self):
        parent_node = ParentNode("p", None, None)
        self.assertRaises(ValueError, parent_node.to_html)

if __name__ == "main":
    unittest.main()
