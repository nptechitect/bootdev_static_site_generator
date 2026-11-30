import unittest
from blocknode import \
    BlockType, \
    block_to_blocktype, \
    markdown_to_blocks, \
    markdown_to_html_node
from consolecolors import *
from htmlnode import \
    HTMLNode, \
    ParentNode, \
    LeafNode

class TestBlockNode(unittest.TestCase):
    def test_markdown_to_blocks(self):
        markdown = """# This is a heading 

This is a paragraph of text. It has some **bold** and _italic_ words inside of it.

- This is the first list item in a list block
- This is a list item
- This is another list item"""

        result = markdown_to_blocks(markdown)
        self.assertEqual(len(result), 3)
        self.assertEqual(result, [
            "# This is a heading",
            "This is a paragraph of text. It has some **bold** and _italic_ words inside of it.",
            "- This is the first list item in a list block\n- This is a list item\n- This is another list item",
        ])

    def test_block_to_blocktype(self):
        cases = [
            ("# This is a heading", BlockType.Heading),
            ("### This is also a heading", BlockType.Heading),
            ("####### This is not a heading", BlockType.Paragraph),
            ("#This is also not a heading", BlockType.Paragraph),
            ("", None),
            ("""```
            This is a code block
            ```""", BlockType.Code),
            ("""```
            This is a code block
            with multiple lines
            ```""", BlockType.Code),
            ("```This is not a code block```", BlockType.Paragraph),
            (">This is a quote", BlockType.Quote),
            (""">Here is a
>Multi-line quote""", BlockType.Quote),
            ("- This is an unordered list with 1 item", BlockType.Unordered_List),
            ("-This is not an unordered list", BlockType.Paragraph),
            (
"""- This is an unordered list with 3 items
- Here's the second
- And the third
""", BlockType.Unordered_List
            ),
            ("1. This is an ordered list with 1 item", BlockType.Ordered_List),
            ("1.This is not an ordered list with 1 item", BlockType.Paragraph),
            (
"""1. This is an ordered list with 3 items
2. Here's the second
3. And the third""", BlockType.Ordered_List
            )
        ]

        print(f"\n=====Block to BlockType=====")
        for case in cases:
            print(f"  Markdown: {case[0]}")
            print(f"  Expected Type: {case[1].value if case[1] != None else "None"}")
            result = block_to_blocktype(case[0])
            print(f"  Actual Type: {result.value if result != None else "None"}")
            self.assertEqual(result, case[1])
            print(f"")

    def test_markdown_to_htmlnode(self):
        cases = [
            ("", ParentNode("div", None)),
            ("""
This is a **bolded** paragraph
text in a p
tag here

this is another paragraph with _italic_ text and `code` here
""", 
                ParentNode("div", [
                    ParentNode("p", [
                        LeafNode(None, "This is a "),
                        LeafNode("b", "bolded"),
                        LeafNode(None, " paragraph\ntext in a p\ntag here")
                    ]),
                    ParentNode("p", [
                        LeafNode(None, "this is another paragraph with "),
                        LeafNode("i", "italic"),
                        LeafNode(None, " text and "),
                        LeafNode("code", "code"),
                        LeafNode(None, " here")
                    ])
                ])
            ),
            ("""
# This is an H1

## This is an H2

#### This is an H4

```
Here we're going to supply a code block
**bold**, _italic_ and other inline
styles should be ignored
```
""",
                ParentNode("div", [
                    ParentNode("h1", [
                        LeafNode(None, "This is an H1")
                        ]),
                    ParentNode("h2", [
                        LeafNode(None, "This is an H2")
                        ]),
                    ParentNode("h4", [
                        LeafNode(None, "This is an H4")
                        ]),
                    ParentNode("pre",[
                        LeafNode("code", "Here we're going to supply a code block\n**bold**, _italic_ and other inline\nstyles should be ignored")
                    ])
                ])
            ),
            ("- This is ul 1\n- This is ul 2\n- This is ul 3",
                ParentNode("div", [
                    ParentNode("ul", [
                        ParentNode("li", [
                            LeafNode(None, "This is ul 1"),
                        ]),
                        ParentNode("li", [
                            LeafNode(None, "This is ul 2"),
                        ]),
                        ParentNode("li", [
                            LeafNode(None, "This is ul 3"),
                        ]),
                    ])
                ])
            ),
            ("1. This is ol 1\n2. This is ol 2\n3. This is ol 3",
                ParentNode("div", [
                    ParentNode("ol", [
                        ParentNode("li", [
                            LeafNode(None, "This is ol 1"),
                        ]),
                        ParentNode("li", [
                            LeafNode(None, "This is ol 2"),
                        ]),
                        ParentNode("li", [
                            LeafNode(None, "This is ol 3"),
                        ]),
                    ])
                ])
            ),
            (">This is a quote",
                ParentNode("div", [
                    ParentNode("blockquote", [
                        LeafNode(None, "This is a quote")
                    ])
                ])
            ),
            (">This is a quote\n>\n>-- Signature",
                ParentNode("div", [
                    ParentNode("blockquote", [
                        LeafNode(None, "This is a quote"),
                        LeafNode(None, ''),
                        LeafNode(None, "-- Signature")
                    ])
                ])
            )
        ]

        print(f"\n=====Markdown to HTML Node=====")

        for case in cases:
            print(f"{CYAN}{BOLD}__Case__{RESET}")
            print(f"  {GREEN}Markdown:{RESET} {case[0]}")
            print(f"  {GREEN}Expected:{RESET} {case[1]}")
            print(f"  {GREEN}Expected HTML:{RESET} {case[1].to_html() if case[1].children is not None else "N/A"}")
            result = markdown_to_html_node(case[0])
            print(f"\n{GREEN}Result:{RESET} {result}\n")
            self.assertEqual(result, case[1])
            if result.children is not None and case[1].children is not None:
                self.assertEqual(result.to_html(), case[1].to_html())

if __name__ == "__main__":
    unittest.main()