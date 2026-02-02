from parent_child_chunker import ParentChildMarkdownChunker

def test_basic_chunking():
    md = """
# Title

Some intro text.

## Section A

Content A.

## Section B

Content B.
"""

    chunker = ParentChildMarkdownChunker(min_parent_chars=10)
    parents, children = chunker.chunk(md)

    assert len(parents) > 0
    assert len(children) > 0
    assert children[0].parent_id is not None
