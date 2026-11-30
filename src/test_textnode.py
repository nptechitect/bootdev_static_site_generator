import unittest
from textnode import TextNode, \
    TextType, \
    text_node_to_html_node, \
    split_nodes_delimiter, \
    extract_markdown_images, \
    extract_markdown_links, \
    split_nodes_image, \
    split_nodes_link, \
    text_to_textnodes

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.Bold)
        node2 = TextNode("This is a text node", TextType.Bold)
        node3 = TextNode("This is a text node", TextType.Bold, None)
        self.assertEqual(node, node2)
        self.assertEqual(node, node3)

    def test_ne(self):
        node = TextNode("This is a text node", TextType.Bold)
        node2 = TextNode("this is a text node", TextType.Bold)
        node3 = TextNode("This is a text node", TextType.Italic)
        self.assertNotEqual(node, node2)
        self.assertNotEqual(node, node3)

    def test_none(self):
        node = TextNode("This is a text node", TextType.Italic, None)
        node2 = TextNode("This is a text node", TextType.Italic, "Some URL")
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.Text)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_split_text_node(self):
        node = TextNode("This is text with a `code block` word", TextType.Text)
        new_nodes = split_nodes_delimiter([node], "`", TextType.Code)
        self.assertEqual(len(new_nodes), 3)
        self.assertEqual(new_nodes[0].text, "This is text with a ")
        self.assertEqual(new_nodes[1].text_type, TextType.Code)

    def test_extract_images(self):
        text1 = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        imgs = extract_markdown_images(text1)
        self.assertEqual(len(imgs), 2)
        self.assertEqual(imgs[0][1], "https://i.imgur.com/aKaOqIh.gif")

        text2 = "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and a [link](https://google.com)"
        imgs = extract_markdown_images(text2)
        self.assertEqual(len(imgs), 1)
        self.assertEqual(imgs[0][1], "https://i.imgur.com/zjjcJKZ.png")


    def test_extract_links(self):
        text1 = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        links = extract_markdown_links(text1)
        self.assertEqual(len(links), 2)
        self.assertEqual(links[0][1], "https://www.boot.dev")

        text2 = "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and a [link](https://google.com)"
        links = extract_markdown_links(text2)
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0][1], "https://google.com")

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.Text
        )
        new_nodes = split_nodes_image([node])
        self.assertEqual(
            [
                TextNode("This is text with an ", TextType.Text),
                TextNode("image", TextType.Image, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.Text),
                TextNode("second image", TextType.Image, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with an [image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.Text
        )
        new_nodes = split_nodes_link([node])
        self.assertEqual(
            [
                TextNode("This is text with an ", TextType.Text),
                TextNode("image", TextType.Link, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ![second image](https://i.imgur.com/3elNhQu.png)", TextType.Text),
            ],
            new_nodes
        )

    def test_text_to_textnodes(self):
        text =  "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"

        nodes = text_to_textnodes(text)
        self.assertEqual(len(nodes), 10)
        self.assertEqual(nodes[2], TextNode(" with an ", TextType.Text))
        self.assertEqual(nodes[-1], TextNode("link", TextType.Link, "https://boot.dev"))

    

if __name__ == "__main__":
    unittest.main()