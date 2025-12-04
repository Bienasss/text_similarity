from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from typing import List, Tuple
import os
from pathlib import Path
try:
    import PyPDF2
except ImportError:
    PyPDF2 = None


class Document:
    def __init__(self, text: str, filepath: str, filename: str):
        self.text = text
        self.filepath = filepath
        self.filename = filename
    
    def __str__(self):
        return self.text


class TextSimilaritySearch:
    
    def __init__(self, documents: List[Document], language: str = 'lithuanian'):
        self.documents = documents
        self.vectorizer = None
        self.document_vectors = None
        self._build_index()
    
    def _build_index(self):
        texts = [doc.text for doc in self.documents]
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words=None,
            ngram_range=(1, 1),
            min_df=1,
            max_df=0.95
        )
        
        self.document_vectors = self.vectorizer.fit_transform(texts)
    
    def search(self, query: str, top_k: int = 5) -> List[Tuple[Document, float, int]]:
        if not query.strip():
            return []
        
        query_vector = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vector, self.document_vectors)[0]
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        results = []
        for idx in top_indices:
            if similarities[idx] > 0:
                results.append((
                    self.documents[idx],
                    float(similarities[idx]),
                    int(idx)
                ))
        
        return results
    
    def get_vocabulary(self) -> List[str]:
        return self.vectorizer.get_feature_names_out().tolist()
    
    def get_document_count(self) -> int:
        return len(self.documents)


def extract_text_from_pdf(filepath: str) -> str:
    if PyPDF2 is None:
        raise ImportError("PyPDF2 is required. Install it with: pip install PyPDF2")
    
    text = ""
    try:
        with open(filepath, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
    except Exception as e:
        print(f"Warning: Could not extract text from {filepath}: {e}")
    
    return text.strip()


def load_documents_from_pdf_folder(folder_path: str, recursive: bool = True) -> List[Document]:
    documents = []
    folder = Path(folder_path)
    
    if recursive:
        pdf_files = list(folder.rglob("*.pdf"))
    else:
        pdf_files = list(folder.glob("*.pdf"))
    
    for pdf_file in pdf_files:
        text = extract_text_from_pdf(str(pdf_file))
        if text:
            doc = Document(
                text=text,
                filepath=str(pdf_file),
                filename=pdf_file.name
            )
            documents.append(doc)
    
    return documents


def load_documents_from_file(filepath: str) -> List[Document]:
    documents = []
    with open(filepath, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            text = line.strip()
            if text:
                doc = Document(
                    text=text,
                    filepath=filepath,
                    filename=f"{Path(filepath).name}:{line_num}"
                )
                documents.append(doc)
    return documents
