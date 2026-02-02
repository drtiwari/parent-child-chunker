from typing import List, Tuple
from .models import ParentChunk, ChildChunk
from .markdown_parser import parse_markdown_sections
from .policies import DefaultSizingPolicy
from .utils import stable_id


class ParentChildMarkdownChunker:
    def __init__(
        self,
        min_parent_chars: int = 800,
        max_parent_chars: int = 4000,
        child_chunk_size: int = 512,
        child_overlap: int = 64,
    ):
        self.policy = DefaultSizingPolicy(min_parent_chars, max_parent_chars)
        self.child_chunk_size = child_chunk_size
        self.child_overlap = child_overlap

    def chunk(self, markdown: str) -> Tuple[List[ParentChunk], List[ChildChunk]]:
        sections = parse_markdown_sections(markdown)

        parents: List[ParentChunk] = []
        buffer = ""

        for content, header_path, start, end in sections:
            if self.policy.should_merge(buffer):
                buffer += "\n\n" + content
            else:
                pid = stable_id(buffer)
                parents.append(
                    ParentChunk(
                        id=pid,
                        content=buffer.strip(),
                        header_path=header_path,
                        start_char=start,
                        end_char=end,
                        metadata={"header_path": header_path},
                    )
                )
                buffer = content

        if buffer.strip():
            pid = stable_id(buffer)
            parents.append(
                ParentChunk(
                    id=pid,
                    content=buffer.strip(),
                    header_path=[],
                    start_char=0,
                    end_char=len(markdown),
                    metadata={},
                )
            )

        children = self._make_children(parents)
        return parents, children

    def _make_children(self, parents: List[ParentChunk]) -> List[ChildChunk]:
        children: List[ChildChunk] = []

        for parent in parents:
            text = parent.content
            start = 0

            while start < len(text):
                end = start + self.child_chunk_size
                chunk_text = text[start:end]

                cid = stable_id(parent.id + chunk_text)
                children.append(
                    ChildChunk(
                        id=cid,
                        parent_id=parent.id,
                        content=chunk_text,
                        start_char=start,
                        end_char=end,
                        metadata={
                            "parent_id": parent.id,
                            "header_path": parent.header_path,
                        },
                    )
                )

                start += self.child_chunk_size - self.child_overlap

        return children
