from htmlnode import HTMLNode

class LeafNode(HTMLNode):

    def __init__(self, tag: str | None, value: str | None, props: dict[str, str] | None=None) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value == None:
            raise ValueError("Leaf nodes must have a value")

        elif self.tag == None:
            return self.value

        return_string = f"<{self.tag}"

        if self.props is not None:
            for prop in self.props:
                return_string += f' {prop}="{self.props[prop]}"'

        return_string += f">{self.value}</{self.tag}>"
        return return_string

    def __repr__(self) -> str:
            return f"LeafNode({self.tag}, {self.value}, {self.props})"
