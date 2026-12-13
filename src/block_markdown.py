def markdown_to_blocks(markdown: str) -> list[str]:
    block_list = markdown.split("\n\n")
    formatted_block_list = []

    for block in block_list:
        stripped_block = block.strip()
        if stripped_block != "":
            formatted_block_list.append(stripped_block)

    return formatted_block_list
