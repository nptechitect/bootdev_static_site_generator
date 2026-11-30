import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_repr(self):
        node = HTMLNode("p", "This is a paragraph")
        self.assertIsNotNone(node)
        self.assertEqual(f"{node}", "HTMLNode(p, This is a paragraph, None, None)")

    def test_tag(self):
        node = HTMLNode("a", "This is a link")
        self.assertEqual(node.tag, "a")

        node = HTMLNode("h1", "This is a header")
        self.assertEqual(node.tag, "h1")

    def test_props_rendering(self):
        node = HTMLNode("a", None, None, {"Props 1": "value 1", "Props 2": "another property"})
        self.assertEqual(node.props_to_html(), " Props 1=\"value 1\" Props 2=\"another property\"")
        node = HTMLNode("a", None, None, None)
        self.assertEqual(node.props_to_html(), "")

class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span><b>grandchild</b></span></div>")
