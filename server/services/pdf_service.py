import os
import json
import uuid
from typing import List, Dict, Any, Optional
from datetime import datetime
import logging
import PyPDF2
import fitz  # PyMuPDF
from sentence_transformers import SentenceTransformer
import numpy as np
import pickle
from pathlib import Path

from models.chat_models import DocumentInfo

logger = logging.getLogger(__name__)

class PDFService:
    def __init__(self):
        self.data_dir = Path("data")
        self.uploads_dir = self.data_dir / "uploads"
        self.processed_dir = self.data_dir / "processed"
        self.embeddings_dir = self.data_dir / "embeddings"
        
        # Create directories
        for dir_path in [self.uploads_dir, self.processed_dir, self.embeddings_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)
        
        # Initialize embedding model
        self.embedding_model = None
        self._load_embedding_model()
        
        # Store for processed documents
        self.documents_store = {}
        self._load_documents_store()
    
    def _load_embedding_model(self):
        """Load the sentence transformer model for embeddings"""
        try:
            self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
            logger.info("Embedding model loaded successfully")
        except Exception as e:
            logger.error(f"Error loading embedding model: {str(e)}")
            self.embedding_model = None
    
    def _load_documents_store(self):
        """Load the documents store from disk"""
        store_path = self.processed_dir / "documents_store.json"
        if store_path.exists():
            try:
                with open(store_path, 'r') as f:
                    self.documents_store = json.load(f)
                logger.info(f"Loaded {len(self.documents_store)} documents from store")
            except Exception as e:
                logger.error(f"Error loading documents store: {str(e)}")
                self.documents_store = {}
    
    def _save_documents_store(self):
        """Save the documents store to disk"""
        store_path = self.processed_dir / "documents_store.json"
        try:
            with open(store_path, 'w') as f:
                json.dump(self.documents_store, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving documents store: {str(e)}")
    
    async def process_pdf(self, file_path: str, file_id: str) -> Dict[str, Any]:
        """Process a PDF file and extract text with embeddings"""
        try:
            # Extract text from PDF
            text_chunks = self._extract_text_from_pdf(file_path)
            
            # Generate embeddings if model is available
            embeddings = None
            if self.embedding_model and text_chunks:
                embeddings = self._generate_embeddings(text_chunks)
                # Save embeddings
                embeddings_path = self.embeddings_dir / f"{file_id}.pkl"
                with open(embeddings_path, 'wb') as f:
                    pickle.dump(embeddings, f)
            
            # Save processed text
            processed_data = {
                "file_id": file_id,
                "filename": os.path.basename(file_path),
                "file_path": file_path,
                "text_chunks": text_chunks,
                "processed_at": datetime.now().isoformat(),
                "pages": len(text_chunks),
                "chunks": sum(len(chunks) for chunks in text_chunks.values())
            }
            
            processed_path = self.processed_dir / f"{file_id}.json"
            with open(processed_path, 'w') as f:
                json.dump(processed_data, f, indent=2)
            
            # Update documents store
            self.documents_store[file_id] = {
                "filename": processed_data["filename"],
                "file_path": file_path,
                "processed_at": processed_data["processed_at"],
                "pages": processed_data["pages"],
                "chunks": processed_data["chunks"]
            }
            self._save_documents_store()
            
            logger.info(f"Successfully processed PDF {file_id}")
            return {
                "pages": processed_data["pages"],
                "chunks": processed_data["chunks"]
            }
        
        except Exception as e:
            logger.error(f"Error processing PDF {file_id}: {str(e)}")
            raise
    
    def _extract_text_from_pdf(self, file_path: str) -> Dict[int, List[str]]:
        """Extract text from PDF using PyMuPDF for better text extraction"""
        text_chunks = {}
        
        try:
            # Use PyMuPDF for better text extraction
            doc = fitz.open(file_path)
            
            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                text = page.get_text()
                
                if text.strip():
                    # Split text into chunks (paragraphs or sentences)
                    chunks = self._split_text_into_chunks(text)
                    text_chunks[page_num + 1] = chunks
                
            doc.close()
            
        except Exception as e:
            logger.warning(f"PyMuPDF failed, falling back to PyPDF2: {str(e)}")
            # Fallback to PyPDF2
            try:
                with open(file_path, 'rb') as file:
                    pdf_reader = PyPDF2.PdfReader(file)
                    
                    for page_num, page in enumerate(pdf_reader.pages):
                        text = page.extract_text()
                        
                        if text.strip():
                            chunks = self._split_text_into_chunks(text)
                            text_chunks[page_num + 1] = chunks
                            
            except Exception as e2:
                logger.error(f"Both PDF extraction methods failed: {str(e2)}")
                raise
        
        return text_chunks
    
    def _split_text_into_chunks(self, text: str, max_chunk_size: int = 500) -> List[str]:
        """Split text into smaller chunks for better retrieval"""
        # Clean the text
        text = text.replace('\n', ' ').replace('\r', ' ')
        text = ' '.join(text.split())  # Remove extra whitespace
        
        # Split by sentences first
        sentences = text.split('. ')
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
                
            # Add period back if it was removed
            if not sentence.endswith('.') and not sentence.endswith('!') and not sentence.endswith('?'):
                sentence += '.'
            
            # Check if adding this sentence would exceed chunk size
            if len(current_chunk) + len(sentence) + 1 > max_chunk_size:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence
            else:
                if current_chunk:
                    current_chunk += " " + sentence
                else:
                    current_chunk = sentence
        
        # Add the last chunk
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks
    
    def _generate_embeddings(self, text_chunks: Dict[int, List[str]]) -> Dict[int, List[np.ndarray]]:
        """Generate embeddings for text chunks"""
        embeddings = {}
        
        for page_num, chunks in text_chunks.items():
            page_embeddings = []
            for chunk in chunks:
                try:
                    embedding = self.embedding_model.encode(chunk)
                    page_embeddings.append(embedding)
                except Exception as e:
                    logger.error(f"Error generating embedding for chunk: {str(e)}")
                    # Use zero vector as fallback
                    page_embeddings.append(np.zeros(384))  # MiniLM embedding size
            
            embeddings[page_num] = page_embeddings
        
        return embeddings
    
    def search_similar_chunks(self, query: str, file_ids: List[str], top_k: int = 5) -> List[Dict[str, Any]]:
        """Search for similar text chunks using embeddings"""
        if not self.embedding_model:
            logger.warning("Embedding model not available, using keyword search")
            return self._keyword_search(query, file_ids, top_k)
        
        try:
            # Generate query embedding
            query_embedding = self.embedding_model.encode(query)
            
            results = []
            
            for file_id in file_ids:
                if file_id not in self.documents_store:
                    continue
                
                # Load processed data
                processed_path = self.processed_dir / f"{file_id}.json"
                embeddings_path = self.embeddings_dir / f"{file_id}.pkl"
                
                if not processed_path.exists() or not embeddings_path.exists():
                    continue
                
                with open(processed_path, 'r') as f:
                    processed_data = json.load(f)
                
                with open(embeddings_path, 'rb') as f:
                    embeddings = pickle.load(f)
                
                # Calculate similarities
                for page_num, page_chunks in processed_data["text_chunks"].items():
                    page_num_int = int(page_num)
                    if page_num_int not in embeddings:
                        continue
                    
                    page_embeddings = embeddings[page_num_int]
                    
                    for i, (chunk, embedding) in enumerate(zip(page_chunks, page_embeddings)):
                        # Calculate cosine similarity
                        similarity = np.dot(query_embedding, embedding) / (
                            np.linalg.norm(query_embedding) * np.linalg.norm(embedding)
                        )
                        
                        results.append({
                            "file_id": file_id,
                            "filename": processed_data["filename"],
                            "page": page_num_int,
                            "chunk_index": i,
                            "text": chunk,
                            "similarity": float(similarity)
                        })
            
            # Sort by similarity and return top_k
            results.sort(key=lambda x: x["similarity"], reverse=True)
            return results[:top_k]
        
        except Exception as e:
            logger.error(f"Error in similarity search: {str(e)}")
            return self._keyword_search(query, file_ids, top_k)
    
    def _keyword_search(self, query: str, file_ids: List[str], top_k: int = 5) -> List[Dict[str, Any]]:
        """Fallback keyword-based search"""
        query_words = query.lower().split()
        results = []
        
        for file_id in file_ids:
            if file_id not in self.documents_store:
                continue
            
            processed_path = self.processed_dir / f"{file_id}.json"
            if not processed_path.exists():
                continue
            
            with open(processed_path, 'r') as f:
                processed_data = json.load(f)
            
            for page_num, page_chunks in processed_data["text_chunks"].items():
                for i, chunk in enumerate(page_chunks):
                    chunk_lower = chunk.lower()
                    score = sum(1 for word in query_words if word in chunk_lower)
                    
                    if score > 0:
                        results.append({
                            "file_id": file_id,
                            "filename": processed_data["filename"],
                            "page": int(page_num),
                            "chunk_index": i,
                            "text": chunk,
                            "similarity": score / len(query_words)
                        })
        
        results.sort(key=lambda x: x["similarity"], reverse=True)
        return results[:top_k]
    
    def list_processed_files(self) -> List[Dict[str, Any]]:
        """List all processed files"""
        files = []
        for file_id, info in self.documents_store.items():
            files.append({
                "file_id": file_id,
                "filename": info["filename"],
                "processed_at": info["processed_at"],
                "pages": info["pages"],
                "chunks": info["chunks"]
            })
        return files
    
    def delete_file(self, file_id: str) -> bool:
        """Delete a processed file and its data"""
        if file_id not in self.documents_store:
            return False
        
        try:
            # Remove from store
            file_info = self.documents_store.pop(file_id)
            
            # Delete files
            processed_path = self.processed_dir / f"{file_id}.json"
            embeddings_path = self.embeddings_dir / f"{file_id}.pkl"
            
            if processed_path.exists():
                processed_path.unlink()
            
            if embeddings_path.exists():
                embeddings_path.unlink()
            
            # Delete original file if it exists
            if "file_path" in file_info and os.path.exists(file_info["file_path"]):
                os.remove(file_info["file_path"])
            
            self._save_documents_store()
            logger.info(f"Deleted file {file_id}")
            return True
        
        except Exception as e:
            logger.error(f"Error deleting file {file_id}: {str(e)}")
            return False