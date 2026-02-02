from parent_child_chunker import ParentChildMarkdownChunker

with open("example.md", "r", encoding="utf-8") as f:
    markdown = f.read()

chunker = ParentChildMarkdownChunker()
parents, children = chunker.chunk(markdown)

for child in children[:3]:
    print("Parent:", child.parent_id)
    print("Content:", child.content[:200])
    print("---")
