from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, UnstructuredMarkdownLoader
import logging
from unstructured.partition.pdf import partition_pdf

from langchain_core.documents import Document
from uuid import uuid4


class KnowledgeProcessor:
    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=150,
            separators=["\n\n", "\n", ".", "!", "?", " ", ""]
        )

    def process_file(self, file_path: str):
        """Loads and chunks a document (PDF or MD)."""
        if file_path.endswith(".pdf"):
            loader = PyPDFLoader(file_path)
        else:
            loader = UnstructuredMarkdownLoader(file_path)
        
        documents = loader.load()
        chunks = self.splitter.split_documents(documents)
        return chunks
    
class AdvancedPDFProcessor(KnowledgeProcessor):
    def process_with_tables(self, file_path: str):
        # Uses layout analysis to identify tables and extract them as HTML/Markdown
        elements = partition_pdf(
            filename=file_path,
            strategy="hi_res", # Uses object detection for tables
            infer_table_structure=True
        )
        # Separate narrative text from tabular data
        # Tables are vectorized differently to preserve row/column logic
        return elements
    
class SmallToBigProcessor(KnowledgeProcessor):
    """
    Decouples retrieval text from context text. 
    Stores 'Child' vectors that point to 'Parent' context.
    """
    def process_medical_paper(self, file_path: str):
        loader = PyPDFLoader(file_path)
        parent_docs = loader.load()
        
        child_chunks = []
        for parent in parent_docs:
            parent_id = str(uuid4())
            # Parent: Full context for the LLM
            parent.metadata["doc_id"] = parent_id
            
            # Children: Small sentences for high-precision vector hits
            sentences = parent.page_content.split(". ")
            for sentence in sentences:
                if len(sentence) > 40: # Ignore fragments
                    child_chunks.append(Document(
                        page_content=sentence,
                        metadata={"parent_id": parent_id, "source": parent.metadata["source"]}
                    ))
        return child_chunks, parent_docs