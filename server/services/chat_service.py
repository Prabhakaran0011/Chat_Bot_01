import os
import openai
from typing import List, Dict, Any, Optional
import logging
from datetime import datetime

from services.pdf_service import PDFService
from services.session_service import SessionService
from models.chat_models import Citation

logger = logging.getLogger(__name__)

class ChatService:
    def __init__(self):
        self.pdf_service = None
        self.session_service = None
        self.openai_client = None
        
    async def initialize(self):
        """Initialize the chat service with dependencies"""
        self.pdf_service = PDFService()
        self.session_service = SessionService()
        
        # Initialize OpenAI client
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            self.openai_client = openai.OpenAI(api_key=api_key)
            logger.info("OpenAI client initialized")
        else:
            logger.warning("OpenAI API key not found. Using mock responses.")
    
    async def process_message(self, message: str, session_id: str, file_ids: List[str]) -> Dict[str, Any]:
        """Process a chat message and return response with citations"""
        try:
            # Get session context
            session = self.session_service.get_session(session_id)
            context_messages = []
            
            if session and session.get("messages"):
                # Get last few messages for context
                recent_messages = session["messages"][-6:]  # Last 3 exchanges
                for msg in recent_messages:
                    context_messages.append({
                        "role": msg["role"],
                        "content": msg["content"]
                    })
            
            # Search for relevant content in PDFs
            relevant_chunks = []
            citations = []
            
            if file_ids:
                relevant_chunks = self.pdf_service.search_similar_chunks(
                    query=message,
                    file_ids=file_ids,
                    top_k=5
                )
                
                # Create citations
                for i, chunk in enumerate(relevant_chunks):
                    citations.append(Citation(
                        page=chunk["page"],
                        text=chunk["text"][:200] + "..." if len(chunk["text"]) > 200 else chunk["text"],
                        file_id=chunk["file_id"],
                        filename=chunk["filename"],
                        confidence=chunk["similarity"]
                    ))
            
            # Generate response
            if self.openai_client:
                response_text = await self._generate_openai_response(
                    message, context_messages, relevant_chunks
                )
            else:
                response_text = self._generate_mock_response(message, relevant_chunks)
            
            return {
                "response": response_text,
                "citations": [citation.dict() for citation in citations]
            }
        
        except Exception as e:
            logger.error(f"Error processing message: {str(e)}")
            return {
                "response": f"I apologize, but I encountered an error processing your question: {str(e)}",
                "citations": []
            }
    
    async def _generate_openai_response(self, message: str, context_messages: List[Dict], relevant_chunks: List[Dict]) -> str:
        """Generate response using OpenAI GPT"""
        try:
            # Build context from relevant chunks
            context_text = ""
            if relevant_chunks:
                context_text = "\n\nRelevant information from drug documentation:\n"
                for i, chunk in enumerate(relevant_chunks, 1):
                    context_text += f"\n{i}. From {chunk['filename']}, page {chunk['page']}:\n{chunk['text']}\n"
            
            # Build system prompt
            system_prompt = """You are a healthcare drug information assistant. Your role is to provide accurate, helpful information about medications based on official drug documentation.

IMPORTANT GUIDELINES:
1. Only provide information that is directly supported by the provided drug documentation
2. Always cite the specific page and document when referencing information
3. If asked about dosage, administration, contraindications, side effects, or interactions, be precise and reference the source
4. If the provided documentation doesn't contain the requested information, clearly state this
5. Never provide medical advice or recommendations - only factual information from the documentation
6. Encourage users to consult healthcare professionals for medical decisions
7. Be clear about any limitations or warnings mentioned in the documentation

Remember: You are providing information from drug labels and documentation, not medical advice."""
            
            # Build messages for the API
            messages = [{"role": "system", "content": system_prompt}]
            
            # Add context messages
            messages.extend(context_messages)
            
            # Add current message with context
            user_message = message
            if context_text:
                user_message += context_text
            
            messages.append({"role": "user", "content": user_message})
            
            # Call OpenAI API
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=1000,
                temperature=0.3,  # Lower temperature for more factual responses
                top_p=0.9
            )
            
            return response.choices[0].message.content.strip()
        
        except Exception as e:
            logger.error(f"Error calling OpenAI API: {str(e)}")
            return self._generate_mock_response(message, relevant_chunks)
    
    def _generate_mock_response(self, message: str, relevant_chunks: List[Dict]) -> str:
        """Generate a mock response when OpenAI is not available"""
        if not relevant_chunks:
            return """I understand you're asking about drug information, but I don't have access to any uploaded drug documentation at the moment. 

To help you, please:
1. Upload PDF files containing drug labels or medication information
2. Ask your question again after the files are processed

Please note: I can only provide information based on the official drug documentation you upload. For medical advice, always consult with a healthcare professional."""
        
        # Create a basic response based on available chunks
        response = f"Based on the uploaded drug documentation, I found the following relevant information:\n\n"
        
        for i, chunk in enumerate(relevant_chunks[:3], 1):
            response += f"{i}. From {chunk['filename']}, page {chunk['page']}:\n"
            response += f"   {chunk['text'][:300]}{'...' if len(chunk['text']) > 300 else ''}\n\n"
        
        response += """Please note: This information is extracted from the uploaded drug documentation. For complete details, refer to the full document. Always consult with a healthcare professional for medical advice and decisions."""
        
        return response
    
    def _extract_drug_entities(self, text: str) -> List[str]:
        """Extract potential drug names and medical terms from text"""
        # This is a simple implementation - in production, you might use NER models
        medical_keywords = [
            'dosage', 'dose', 'mg', 'ml', 'tablet', 'capsule', 'injection',
            'contraindication', 'side effect', 'adverse reaction', 'interaction',
            'precaution', 'warning', 'administration', 'indication', 'pregnancy',
            'pediatric', 'geriatric', 'renal', 'hepatic', 'overdose'
        ]
        
        text_lower = text.lower()
        found_terms = [term for term in medical_keywords if term in text_lower]
        return found_terms