from abc import ABC, abstractmethod
from typing import Dict, Any, List
from models.entities import Document, AnalysisResult, AnalyzedClause, RiskAssessment
from services.llm_service import LLMProvider

class AnalyzerStrategy(ABC):
    """Strategy interface for different analysis types."""
    
    def __init__(self, llm_service: LLMProvider):
        self.llm = llm_service

    @abstractmethod
    def analyze(self, document: Document) -> Any:
        pass

class ClauseClassifier(AnalyzerStrategy):
    """Identifies and classifies clauses."""
    
    def analyze(self, document: Document) -> List[AnalyzedClause]:
        prompt = f"""
        Analyze the following legal document text and extract key clauses.
        Return a JSON list where each item has 'type' (e.g., Confidentiality, Indemnity, Termination) and 'text' (the exact clause text).
        
        Document Text (first 2000 chars):
        {document.content[:2000]}...
        """
        result = self.llm.generate_json(prompt)
        clauses = []
        if isinstance(result, list):
            for item in result:
                clauses.append(AnalyzedClause(
                    clause_type=item.get('type', 'Unknown'),
                    text=item.get('text', ''),
                    confidence=0.9
                ))
        elif isinstance(result, dict) and 'clauses' in result:
             for item in result['clauses']:
                clauses.append(AnalyzedClause(
                    clause_type=item.get('type', 'Unknown'),
                    text=item.get('text', ''),
                    confidence=0.9
                ))
        return clauses

class RiskScorer(AnalyzerStrategy):
    """Evaluates risk."""
    
    def analyze(self, document: Document) -> RiskAssessment:
        prompt = f"""
        Evaluate the risk of this legal document on a scale of 1-100.
        Return JSON with: 'score' (int), 'level' (Low/Medium/High), 'explanation' (string), 'flagged_terms' (list of strings).
        
        Document Text (first 2000 chars):
        {document.content[:2000]}...
        """
        data = self.llm.generate_json(prompt)
        return RiskAssessment(
            score=data.get('score', 0),
            level=data.get('level', 'Unknown'),
            explanation=data.get('explanation', 'Analysis failed'),
            flagged_terms=data.get('flagged_terms', [])
        )

class RewriteSuggester(AnalyzerStrategy):
    """Suggests rewrites for risky clauses."""
    
    def analyze(self, document: Document) -> Dict[str, str]:
        # Simplified: just ask for general improvements
        prompt = f"""
        Identify 2-3 clauses that are poorly worded or risky in this document and provide safer alternatives.
        Return JSON where keys are the original text snippet and values are the suggested rewrite.
        
        Document Text (first 2000 chars):
        {document.content[:2000]}...
        """
        return self.llm.generate_json(prompt)

class AnalysisEngine:
    """Facade to orchestrate the analysis process."""
    
    def __init__(self, llm_provider: LLMProvider):
        self.clause_classifier = ClauseClassifier(llm_provider)
        self.risk_scorer = RiskScorer(llm_provider)
        self.rewrite_suggester = RewriteSuggester(llm_provider)
        self.llm = llm_provider

    def analyze_document(self, document: Document) -> AnalysisResult:
        # Parallel execution could be done here, but sequential is fine for now
        clauses = self.clause_classifier.analyze(document)
        risk = self.risk_scorer.analyze(document)
        rewrites = self.rewrite_suggester.analyze(document)
        
        # Generate a summary
        summary_prompt = f"Summarize this legal document in 3 sentences:\n{document.content[:2000]}"
        summary = self.llm.generate_content(summary_prompt)
        
        return AnalysisResult(
            document_id=document.filename,
            clauses=clauses,
            risk_assessment=risk,
            rewrite_suggestions=rewrites,
            summary=summary
        )
