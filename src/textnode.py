from enum import Enum
from htmlnode import LeafNode
import re

class TextType(Enum):
    Text = "Text"
    Bold = "Bold"
    Italic = "Italic"
    Code = "Code"
    Link = "Link"
    Image = "Image"

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    match(text_node.text_type):
        case TextType.Text:
            return LeafNode(None, text_node.text)
        case TextType.Bold:
            return LeafNode("b", text_node.text)
        case TextType.Italic:
            return LeafNode("i", text_node.text)
        case TextType.Code:
            return LeafNode("code", text_node.text)
        case TextType.Link:
            return LeafNode("a", text_node.text, {"href": text_node.url})
        case TextType.Image:
            return LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
        case _:
            raise Exception("invalid TextType")

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []
    if len(old_nodes) == 0:
        return result
    
    for node in old_nodes:
        if len(node.text) == 0:
            continue
        if node.text_type != TextType.Text:
            result.append(node)
            continue
        parts = node.text.split(delimiter)
        if len(parts) <= 1:
            if parts[0] == node.text:
                # This found no markup delimiter, so just append the current node
                result.append(node)
                continue
            raise Exception(f'invalid Markdown syntax: "{node.text}"')

        for i in range(len(parts)):
            # Starting at index 1 every other itme should be the block matching the
            # supplied TextType so set the node to the same type. Else it's just a
            # Text type.
            if (i + 1) % 2 == 0:
                result.append(TextNode(parts[i], text_type))
            else:
                result.append(TextNode(parts[i], TextType.Text))

    return result

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    if len(old_nodes) == 0:
        return result
    
    for node in old_nodes:
        if len(node.text) == 0:
            continue
        if node.text_type != TextType.Text:
            result.append(node)
            continue
        
        images = extract_markdown_images(node.text)
        text = node.text
        idx = 0
        for img in images:
            text = text.replace(f'![{img[0]}]({img[1]})', f"~{idx}~")
            idx += 1
        
        parts = text.split("~")
        for i in range(len(parts)):
            if len(parts[i]) <= 0:
                continue
            # Starting at index 1 every other itme should be the image block
            # so insert the image node here.
            if (i + 1) % 2 == 0:
                img_parts = images[int(parts[i])]
                result.append(TextNode(img_parts[0], TextType.Image, img_parts[1]))
            else:
                result.append(TextNode(parts[i], TextType.Text))
        
    return result

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    if len(old_nodes) == 0:
        return result

    for node in old_nodes:
        if len(node.text) == 0:
            continue
        if node.text_type != TextType.Text:
            result.append(node)
            continue
        
        links = extract_markdown_links(node.text)
        text = node.text
        idx = 0

        for link in links:
            text = text.replace(f'[{link[0]}]({link[1]})', f"~{idx}~")
            idx += 1

        parts = text.split("~")
        for i in range(len(parts)):
            if len(parts[i]) <= 0:
                continue
            # Starting at index 1 every other item should be teh link block
            # so insert the link node there
            if (i + 1) % 2 == 0:
                link_parts = links[int(parts[i])]
                result.append(TextNode(link_parts[0], TextType.Link, link_parts[1]))
            else:
                result.append(TextNode(parts[i], TextType.Text))
    return result
        
def extract_markdown_images(text: str) -> list[(str, str)]:
    if len(text) <= 0:
        return []

    return re.findall(r"!{1}\[(.*?)\]\((.*?)\)", text)

def extract_markdown_links(text: str) -> list[(str, str)]:
    if len(text) <= 0:
        return []
    
    return re.findall(r"(?<!!)\[(.*?)\]\((.*?)\)", text)

def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = []
    
    # Get all the images and links first
    nodes = split_nodes_image([TextNode(text, TextType.Text)])
    nodes = split_nodes_link(nodes)

    # Split on leaf elements
    delimiters = {"**": TextType.Bold, "_": TextType.Italic, "`": TextType.Code}
    for delim in delimiters:
        nodes = split_nodes_delimiter(nodes, delim, delimiters[delim])
    return nodes

class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str | None = None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: TextNode) -> bool:
        if self.text != other.text:
            return False
        if self.text_type != other.text_type:
            return False
        if self.url != other.url:
            return False

        return True

    def __repr__(self) -> str:
        return f'TextNode({self.text}, {self.text_type.value}, {self.url})'
    
