from typing import List
from parent_child_chunker.models import ChildChunk

try:
    from langchain_core.documents import Document
except ImportError as e:
    raise ImportError(
        "LangChain is not installed. "
        "Install with: pip install langchain-core"
    ) from e


def children_to_langchain(children: List[ChildChunk]) -> List[Document]:
    docs = []
    for child in children:
        docs.append(
            Document(
                page_content=child.content,
                metadata=child.metadata | {"id": child.id},
            )
        )
    return docs
