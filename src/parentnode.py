from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag: str | None, children: list[object] | None, props: dict[str, str] | None=None) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("Parent node must have a tag")

        if self.children is None:
            raise ValueError("Parent node must have children")

        return_string = f"<{self.tag}{self.props_to_html()}>"

        for child in self.children:
            return_string += child.to_html()

        return_string += f"</{self.tag}>"
        return return_string
