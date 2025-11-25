from dataclasses import dataclass, field
from typing import List, Optional, Dict

@dataclass
class Document:
    """Represents an uploaded legal document."""
    filename: str
    file_path: str
    content: str = ""
    metadata: Dict = field(default_factory=dict)

@dataclass
class AnalyzedClause:
    """Represents a detected clause within the document."""
    clause_type: str  # e.g., "Confidentiality", "Indemnity"
    text: str
    confidence: float

@dataclass
class RiskAssessment:
    """Represents the risk evaluation of a document or clause."""
    score: int  # 1-100
    level: str  # "Low", "Medium", "High"
    explanation: str
    flagged_terms: List[str]

@dataclass
class AnalysisResult:
    """Aggregate result of the entire document analysis."""
    document_id: str
    clauses: List[AnalyzedClause]
    risk_assessment: RiskAssessment
    rewrite_suggestions: Dict[str, str]  # Map clause text to suggested rewrite
    summary: str
