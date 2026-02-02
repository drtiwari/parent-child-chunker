import re
from typing import List, Tuple


HEADER_RE = re.compile(r"^(#{1,6})\s+(.*)$")


def parse_markdown_sections(md: str):
    """
    Splits markdown into sections based on headers.
    Preserves header hierarchy.
    """
    lines = md.splitlines()
    sections = []

    current_lines = []
    header_stack: List[Tuple[str, str]] = []
    start_char = 0
    cursor = 0

    for line in lines:
        match = HEADER_RE.match(line)
        if match:
            if current_lines:
                content = "\n".join(current_lines).strip()
                sections.append(
                    (content, list(header_stack), start_char, cursor)
                )
                current_lines = []
                start_char = cursor

            level = len(match.group(1))
            title = match.group(2).strip()
            header_stack = header_stack[: level - 1]
            header_stack.append((f"h{level}", title))

        current_lines.append(line)
        cursor += len(line) + 1

    if current_lines:
        sections.append(
            ("\n".join(current_lines).strip(), list(header_stack), start_char, cursor)
        )

    return sections
