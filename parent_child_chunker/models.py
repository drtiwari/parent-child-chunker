from dataclasses import dataclass
from typing import List, Dict, Tuple


@dataclass
class ParentChunk:
    id: str
    content: str
    header_path: List[Tuple[str, str]]
    start_char: int
    end_char: int
    metadata: Dict


@dataclass
class ChildChunk:
    id: str
    parent_id: str
    content: str
    start_char: int
    end_char: int
    metadata: Dict
