from textnode import TextNode, TextType

def main() -> None:
    text = TextNode("This is some anchor text", TextType.LINK, "https://boot.dev")
    print(text)

main()
