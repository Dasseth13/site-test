class HTMLNode:

    def __init__(self, tag: str | None = None, value: str | None = None, children: list[object] | None = None, props: dict[str, str] | None = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("Method not implemented!")

    def props_to_html(self) -> str:
        if self.props == None or len(self.props.keys()) == 0:
            return ""

        return_string = "{\n"
        for prop in self.props:
            return_string += f' {prop}="{self.props[prop]}"\n'

        return return_string + "}"

    def __eq__(self, other: object) -> bool:
        return self.tag == other.tag and self.value == other.value and self.children == other.children and self.props == other.props

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, {self.children} {self.props})"
