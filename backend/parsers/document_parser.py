from abc import ABC, abstractmethod
import pdfplumber
import docx
import os
from models.entities import Document

class DocumentParser(ABC):
    """Abstract Base Class for document parsers."""
    
    @abstractmethod
    def parse(self, file_path: str) -> Document:
        """Parses the file and returns a Document object."""
        pass

class PDFParser(DocumentParser):
    """Concrete implementation for parsing PDF files."""
    
    def parse(self, file_path: str) -> Document:
        text = ""
        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
        except Exception as e:
            print(f"Error parsing PDF: {e}")
            
        return Document(
            filename=os.path.basename(file_path),
            file_path=file_path,
            content=text,
            metadata={"type": "pdf"}
        )

class DocxParser(DocumentParser):
    """Concrete implementation for parsing DOCX files."""
    
    def parse(self, file_path: str) -> Document:
        text = ""
        try:
            doc = docx.Document(file_path)
            text = "\n".join([para.text for para in doc.paragraphs])
        except Exception as e:
            print(f"Error parsing DOCX: {e}")
            
        return Document(
            filename=os.path.basename(file_path),
            file_path=file_path,
            content=text,
            metadata={"type": "docx"}
        )

class ParserFactory:
    """Factory to get the correct parser based on file extension."""
    
    @staticmethod
    def get_parser(file_path: str) -> DocumentParser:
        _, ext = os.path.splitext(file_path)
        ext = ext.lower()
        
        if ext == '.pdf':
            return PDFParser()
        elif ext == '.docx':
            return DocxParser()
        else:
            raise ValueError(f"Unsupported file format: {ext}")
