from enum import Enum
import re

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block: str) -> BlockType:
    block = block.strip()
    matches = re.findall(r"#{1,6} .", block)
    if len(matches) != 0:
        return BlockType.HEADING

    if "```\n" == block[0:4] and "```" == block[-3:]:
        return BlockType.CODE

    split_block = block.split("\n")

    if block[0] == ">":
        is_quote = True
        for line in split_block:
            if line[0] != ">":
                is_quote = False
                break

        if is_quote:
            return BlockType.QUOTE

    if block[0] == "-":
        is_unordered_list = True
        for line in split_block:
            if line[0:2] != '- ':
                is_unordered_list = False

        if is_unordered_list:
            return BlockType.UNORDERED_LIST

    if block[0] == "1":
        is_ordered_list = True
        for i in range(0, len(split_block)):
            if split_block[i][0:3] != f"{i+1}. ":
               is_ordered_list = False

        if is_ordered_list:
            return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH
