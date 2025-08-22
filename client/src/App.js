import React, { useState, useEffect } from 'react';
import { v4 as uuidv4 } from 'uuid';
import ChatInterface from './components/ChatInterface';
import FileUpload from './components/FileUpload';
import Sidebar from './components/Sidebar';
import Header from './components/Header';
import { chatService } from './services/chatService';
import { fileService } from './services/fileService';

function App() {
  const [sessionId, setSessionId] = useState(null);
  const [uploadedFiles, setUploadedFiles] = useState([]);
  const [messages, setMessages] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(false);

  useEffect(() => {
    // Initialize session
    const newSessionId = uuidv4();
    setSessionId(newSessionId);
    
    // Load uploaded files
    loadUploadedFiles();
  }, []);

  const loadUploadedFiles = async () => {
    try {
      const files = await fileService.listFiles();
      setUploadedFiles(files);
    } catch (error) {
      console.error('Error loading files:', error);
    }
  };

  const handleFileUpload = async (file) => {
    try {
      setIsLoading(true);
      const result = await fileService.uploadFile(file);
      
      // Add to uploaded files list
      setUploadedFiles(prev => [...prev, {
        file_id: result.file_id,
        filename: result.filename,
        pages: result.pages,
        chunks: result.chunks,
        processed_at: new Date().toISOString()
      }]);

      // Add system message about file upload
      const systemMessage = {
        id: uuidv4(),
        role: 'system',
        content: `✅ Successfully uploaded and processed "${result.filename}" (${result.pages} pages, ${result.chunks} text chunks)`,
        timestamp: new Date().toISOString(),
        citations: []
      };
      
      setMessages(prev => [...prev, systemMessage]);
      
    } catch (error) {
      console.error('Error uploading file:', error);
      
      // Add error message
      const errorMessage = {
        id: uuidv4(),
        role: 'system',
        content: `❌ Error uploading file: ${error.message}`,
        timestamp: new Date().toISOString(),
        citations: []
      };
      
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleSendMessage = async (message) => {
    if (!message.trim() || isLoading) return;

    // Add user message
    const userMessage = {
      id: uuidv4(),
      role: 'user',
      content: message,
      timestamp: new Date().toISOString(),
      citations: []
    };
    
    setMessages(prev => [...prev, userMessage]);
    setIsLoading(true);

    try {
      // Get file IDs for context
      const fileIds = uploadedFiles.map(file => file.file_id);
      
      // Send message to backend
      const response = await chatService.sendMessage({
        message,
        session_id: sessionId,
        file_ids: fileIds
      });

      // Add assistant response
      const assistantMessage = {
        id: uuidv4(),
        role: 'assistant',
        content: response.response,
        timestamp: response.timestamp,
        citations: response.citations || []
      };
      
      setMessages(prev => [...prev, assistantMessage]);
      
    } catch (error) {
      console.error('Error sending message:', error);
      
      // Add error message
      const errorMessage = {
        id: uuidv4(),
        role: 'assistant',
        content: `I apologize, but I encountered an error processing your message: ${error.message}`,
        timestamp: new Date().toISOString(),
        citations: []
      };
      
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleDeleteFile = async (fileId) => {
    try {
      await fileService.deleteFile(fileId);
      setUploadedFiles(prev => prev.filter(file => file.file_id !== fileId));
      
      // Add system message
      const systemMessage = {
        id: uuidv4(),
        role: 'system',
        content: '🗑️ File deleted successfully',
        timestamp: new Date().toISOString(),
        citations: []
      };
      
      setMessages(prev => [...prev, systemMessage]);
      
    } catch (error) {
      console.error('Error deleting file:', error);
    }
  };

  const handleNewSession = () => {
    const newSessionId = uuidv4();
    setSessionId(newSessionId);
    setMessages([]);
  };

  return (
    <div className="flex h-screen bg-gray-50">
      {/* Sidebar */}
      <Sidebar
        isOpen={sidebarOpen}
        onClose={() => setSidebarOpen(false)}
        uploadedFiles={uploadedFiles}
        onDeleteFile={handleDeleteFile}
        onNewSession={handleNewSession}
      />

      {/* Main Content */}
      <div className="flex-1 flex flex-col">
        {/* Header */}
        <Header
          onToggleSidebar={() => setSidebarOpen(!sidebarOpen)}
          uploadedFilesCount={uploadedFiles.length}
        />

        {/* Chat Area */}
        <div className="flex-1 flex">
          {/* Chat Interface */}
          <div className="flex-1 flex flex-col">
            <ChatInterface
              messages={messages}
              onSendMessage={handleSendMessage}
              isLoading={isLoading}
            />
          </div>

          {/* File Upload Panel */}
          <div className="w-80 border-l border-gray-200 bg-white">
            <FileUpload
              onFileUpload={handleFileUpload}
              isLoading={isLoading}
              uploadedFiles={uploadedFiles}
            />
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;