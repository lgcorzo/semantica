"""Shared RetrievedContext dataclass for context retrieval and filtering."""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class RetrievedContext:
    """Retrieved context item."""

    content: str
    score: float
    source: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    related_entities: List[Dict[str, Any]] = field(default_factory=list)
    related_relationships: List[Dict[str, Any]] = field(default_factory=list)
