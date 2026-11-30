class HTMLNode:
    def __init__(self, tag: str | None = None, value: str | None = None, children: list[HTMLNode] | None = None, props: dict[str, str] | None = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def get_str_representation(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

    def __repr__(self) -> str:
        return self.get_str_representation()

    def __str__(self) -> str:
        return self.get_str_representation()

    def __eq__(self, other: HTMLNode) -> bool:
        if other is None:
            return False
        if self.tag != other.tag:
            return False
        if self.value != other.value:
            return False
        if self.children != other.children:
            return False
        if self.props != other.props:
            return False
        return True

    def to_html(self) -> str:
        raise NotImplementedError()

    def props_to_html(self) -> str:
        if self.props is None or len(self.props) == 0:
            return ""

        formatted = [""]
        for prop in self.props:
            formatted.append(f"{prop}=\"{self.props[prop]}\"")
        
        return " ".join(formatted)

class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict[str, str] | None = None) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("All leaf nodes must have a value")
        
        if self.tag is None:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f"LeafNode({self.tag}, {self.value}, {self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list[str, str] | None, props: dict[str, str] | None = None) -> None:
        super().__init__(tag, None, children, props)

    def __repr__(self) -> str:
        return f"""ParentNode({self.tag}, [
{"\n".join(list(map(lambda child: f"{child}", self.children))) if self.children is not None else "None"}
], {self.props_to_html()})"""

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("All parent nodes must have a tag")
        if self.children is None or len(self.children) == 0:
            raise ValueError("All parent nodes must have a child list")
        return f"<{self.tag}>{"\n".join(list(map(lambda child: child.to_html(), self.children)))}</{self.tag}>"

