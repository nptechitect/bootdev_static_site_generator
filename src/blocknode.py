from enum import Enum
from htmlnode import HTMLNode, ParentNode, LeafNode
import re
from textnode import *

class BlockType(Enum):
    Paragraph = "paragraph"
    Heading = "heading"
    Code = "code"
    Quote = "quote"
    Unordered_List = "unordered list"
    Ordered_List = "ordered list"


def markdown_to_blocks(markdown: str) -> list[str]:
    result = []
    if len(markdown) == 0:
        return result
    blocks = markdown.split("\n\n")
    for block in blocks:
        if len(block) == 0:
            continue
        result.append(block.strip())
    return result

def block_to_blocktype(block: str) -> BlockType | None:
    if len(block) == 0:
        return None

    type_data = [
        ("Headings", r"^#{1,6}\s{1}", BlockType.Heading),
        ("Code", r"^`{3}\r?\n+(?:.*?(?:\r?\n)?)*\s?`{3}", BlockType.Code),
        ("Quote", r"^(?!\s?\r?\n)>\s?.*(?:\r?\n)?", BlockType.Quote),
        ("Unordered List", r"^(?:- .*(?:\r?\n)?)+", BlockType.Unordered_List),
        ("Ordered List", r"^(?:[0-9]+\. .*(?:\r?\n)?)+", BlockType.Ordered_List),
    ]

    for data in type_data:
        if re.search(data[1], block):
            return data[2]
    
    return BlockType.Paragraph

def blocktype_to_tag(block_type: BlockType) -> str:
    match(block_type):
        case BlockType.Paragraph:
            return "p"
        case BlockType.Heading:
            return "h"
        case BlockType.Code:
            return "code"
        case BlockType.Quote:
            return "blockquote"
        case BlockType.Unordered_List:
            return "ul"
        case BlockType.Ordered_List:
            return "ol"
        

def markdown_to_html_node(markdown: str) -> HTMLNode | None:
    root = ParentNode("div", None)
    if len(markdown) == 0:
        return root

    children = []
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        # Determine block type and tag
        block_type = block_to_blocktype(block)
        tag = blocktype_to_tag(block_type)
        if block_type == BlockType.Heading:
            # need to add the scale for the heading
            tag = f"{tag}{block.count("#")}"
            block = re.sub(r"#{1,6} ", "", block)

        child_nodes = []

        # Check for children unless it is a code block
        match(block_type):
            case BlockType.Code:
                node = ParentNode("pre", [
                    LeafNode(tag, block.replace('`', '').strip())
                ])
                children.append(node)
            case BlockType.Unordered_List:
                lines = block.split("\n")
                node = ParentNode(tag, [])
                for line in lines:
                    item = re.sub(r"^- ", "", line)
                    item_node = ParentNode("li", [])
                    inline_nodes = text_to_textnodes(item.strip())
                    for inline_node in inline_nodes:
                        item_node.children.append(text_node_to_html_node(inline_node))
                    node.children.append(item_node)
                children.append(node)
            case BlockType.Ordered_List:
                lines = block.split("\n")
                node = ParentNode(tag, [])
                for line in lines:
                    item = re.sub(r"^[0-9]+\. ", "", line)
                    item_node = ParentNode("li", [])
                    inline_nodes = text_to_textnodes(item.strip())
                    for inline_node in inline_nodes:
                        item_node.children.append(text_node_to_html_node(inline_node))
                    node.children.append(item_node)
                children.append(node)
            case BlockType.Quote:
                lines = block.split("\n")
                node = ParentNode(tag, [])
                for line in lines:
                    item = re.sub(r"^> ?", "", line)
                    node.children.append(LeafNode(None, item.strip()))
                children.append(node)
            case _:
                text_nodes = text_to_textnodes(block)
                for node in text_nodes:
                    child_nodes.append(text_node_to_html_node(node))

                # if len(child_nodes) > 0:
                #     for child in child_nodes:
                #         pass

                node = ParentNode(tag, child_nodes)
                children.append(node)
            

    root.children = children
    return root

            