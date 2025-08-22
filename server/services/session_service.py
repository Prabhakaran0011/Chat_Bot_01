import json
import uuid
from typing import Dict, List, Optional, Any
from datetime import datetime
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class SessionService:
    def __init__(self):
        self.sessions_dir = Path("data/sessions")
        self.sessions_dir.mkdir(parents=True, exist_ok=True)
        self.sessions_cache = {}
        self._load_sessions()
    
    def _load_sessions(self):
        """Load existing sessions from disk"""
        try:
            for session_file in self.sessions_dir.glob("*.json"):
                session_id = session_file.stem
                with open(session_file, 'r') as f:
                    self.sessions_cache[session_id] = json.load(f)
            
            logger.info(f"Loaded {len(self.sessions_cache)} sessions")
        except Exception as e:
            logger.error(f"Error loading sessions: {str(e)}")
    
    def _save_session(self, session_id: str):
        """Save a session to disk"""
        try:
            session_file = self.sessions_dir / f"{session_id}.json"
            with open(session_file, 'w') as f:
                json.dump(self.sessions_cache[session_id], f, indent=2)
        except Exception as e:
            logger.error(f"Error saving session {session_id}: {str(e)}")
    
    def get_or_create_session(self, session_id: Optional[str] = None) -> str:
        """Get existing session or create a new one"""
        if session_id and session_id in self.sessions_cache:
            return session_id
        
        # Create new session
        new_session_id = session_id or str(uuid.uuid4())
        self.sessions_cache[new_session_id] = {
            "session_id": new_session_id,
            "created_at": datetime.now().isoformat(),
            "messages": [],
            "file_ids": []
        }
        
        self._save_session(new_session_id)
        logger.info(f"Created new session: {new_session_id}")
        return new_session_id
    
    def get_session(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Get session data"""
        return self.sessions_cache.get(session_id)
    
    def add_message_to_session(self, session_id: str, user_message: str, 
                              assistant_response: str, citations: List[Dict] = None):
        """Add a message exchange to the session"""
        if session_id not in self.sessions_cache:
            self.get_or_create_session(session_id)
        
        session = self.sessions_cache[session_id]
        timestamp = datetime.now().isoformat()
        
        # Add user message
        session["messages"].append({
            "role": "user",
            "content": user_message,
            "timestamp": timestamp,
            "citations": None
        })
        
        # Add assistant response
        session["messages"].append({
            "role": "assistant",
            "content": assistant_response,
            "timestamp": timestamp,
            "citations": citations or []
        })
        
        self._save_session(session_id)
    
    def add_file_to_session(self, session_id: str, file_id: str):
        """Add a file ID to the session"""
        if session_id not in self.sessions_cache:
            self.get_or_create_session(session_id)
        
        session = self.sessions_cache[session_id]
        if file_id not in session["file_ids"]:
            session["file_ids"].append(file_id)
            self._save_session(session_id)
    
    def remove_file_from_session(self, session_id: str, file_id: str):
        """Remove a file ID from the session"""
        if session_id in self.sessions_cache:
            session = self.sessions_cache[session_id]
            if file_id in session["file_ids"]:
                session["file_ids"].remove(file_id)
                self._save_session(session_id)
    
    def delete_session(self, session_id: str) -> bool:
        """Delete a session"""
        if session_id not in self.sessions_cache:
            return False
        
        try:
            # Remove from cache
            del self.sessions_cache[session_id]
            
            # Delete file
            session_file = self.sessions_dir / f"{session_id}.json"
            if session_file.exists():
                session_file.unlink()
            
            logger.info(f"Deleted session: {session_id}")
            return True
        
        except Exception as e:
            logger.error(f"Error deleting session {session_id}: {str(e)}")
            return False
    
    def list_sessions(self) -> List[Dict[str, Any]]:
        """List all sessions"""
        sessions = []
        for session_id, session_data in self.sessions_cache.items():
            sessions.append({
                "session_id": session_id,
                "created_at": session_data["created_at"],
                "message_count": len(session_data["messages"]),
                "file_count": len(session_data.get("file_ids", []))
            })
        
        # Sort by creation date (newest first)
        sessions.sort(key=lambda x: x["created_at"], reverse=True)
        return sessions
    
    def cleanup_old_sessions(self, max_age_days: int = 30):
        """Clean up sessions older than specified days"""
        from datetime import datetime, timedelta
        
        cutoff_date = datetime.now() - timedelta(days=max_age_days)
        sessions_to_delete = []
        
        for session_id, session_data in self.sessions_cache.items():
            try:
                created_at = datetime.fromisoformat(session_data["created_at"])
                if created_at < cutoff_date:
                    sessions_to_delete.append(session_id)
            except Exception as e:
                logger.error(f"Error parsing date for session {session_id}: {str(e)}")
        
        for session_id in sessions_to_delete:
            self.delete_session(session_id)
        
        logger.info(f"Cleaned up {len(sessions_to_delete)} old sessions")