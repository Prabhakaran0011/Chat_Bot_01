from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    file_ids: Optional[List[str]] = None

class Citation(BaseModel):
    page: int
    text: str
    file_id: str
    filename: str
    confidence: float

class ChatResponse(BaseModel):
    response: str
    citations: List[Citation]
    session_id: str
    timestamp: str

class Message(BaseModel):
    role: str  # 'user' or 'assistant'
    content: str
    timestamp: str
    citations: Optional[List[Citation]] = None

class SessionInfo(BaseModel):
    session_id: str
    created_at: str
    messages: List[Message]
    file_ids: List[str]

class DocumentInfo(BaseModel):
    file_id: str
    filename: str
    pages: int
    chunks: int
    processed_at: str
    file_path: str