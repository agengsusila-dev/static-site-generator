from enum import Enum
from htmlnode import LeafNode


class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode():
    def __init__(self, text: str, text_type: TextType, url: str | None = None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TextNode):
            return False
        return (
            self.text_type == other.text_type
            and self.text == other.text
            and self.url == other.url
        )

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"

    def text_node_to_html_node(text_node: TextNode) -> LeafNode:
        text_type = text_node.text_type
        match text_type:
            case text_type.TEXT:
                return LeafNode(None, text_node.text, None)
            case text_type.BOLD:
                return LeafNode("b", text_node.text, None)
            case text_type.ITALIC:
                return LeafNode("i", text_node.text, None)
            case text_type.CODE:
                return LeafNode("code", text_node.text, None)
            case text_type.LINK:
                return LeafNode("a", text_node.text, {"href": text_node.url})
            case text_type.IMAGE:
                return LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
            case _:
                raise Exception("unhandled tag type")

    def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
        new_nodes = []
        for old_node in old_nodes:
            if old_node.text_type is not TextType.TEXT:
                new_nodes.append(old_node)
                continue

            split_nodes = []
            sections = old_node.text.split(delimiter)
            if len(sections) % 2 == 0:
                raise ValueError(
                    "Invalid Markdown, formatted section not closed")

            for i in range(len(sections)):
                if sections[i] == "":
                    continue
                if i % 2 == 0:
                    split_nodes.append(TextNode(sections[i], TextType.TEXT))
                else:
                    split_nodes.append(TextNode(sections[i], text_type))

            new_nodes.extend(split_nodes)

        return new_nodes
