import React, { useState, useRef, useEffect } from 'react';
import { Send, User, Bot } from 'lucide-react';
import ReactMarkdown from 'react-markdown';
import CitationCard from './CitationCard';
import TypingIndicator from './TypingIndicator';

const ChatInterface = ({ messages, onSendMessage, isLoading }) => {
  const [inputMessage, setInputMessage] = useState('');
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, isLoading]);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (inputMessage.trim() && !isLoading) {
      onSendMessage(inputMessage);
      setInputMessage('');
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  const getMessageIcon = (role) => {
    switch (role) {
      case 'user':
        return <User className="w-6 h-6 text-blue-600" />;
      case 'assistant':
        return <Bot className="w-6 h-6 text-green-600" />;
      case 'system':
        return <div className="w-6 h-6 rounded-full bg-gray-400 flex items-center justify-center text-white text-xs">!</div>;
      default:
        return null;
    }
  };

  const getMessageBgColor = (role) => {
    switch (role) {
      case 'user':
        return 'bg-blue-50 border-blue-200';
      case 'assistant':
        return 'bg-white border-gray-200';
      case 'system':
        return 'bg-gray-50 border-gray-200';
      default:
        return 'bg-white border-gray-200';
    }
  };

  return (
    <div className="flex flex-col h-full">
      {/* Welcome Message */}
      {messages.length === 0 && (
        <div className="flex-1 flex items-center justify-center p-8">
          <div className="text-center max-w-2xl">
            <div className="mb-6">
              <Bot className="w-16 h-16 text-medical-500 mx-auto mb-4" />
              <h2 className="text-2xl font-bold text-gray-800 mb-2">
                Healthcare Drug Information Assistant
              </h2>
              <p className="text-gray-600">
                Upload PDF drug labels and ask questions about dosage, administration, 
                contraindications, side effects, and drug interactions.
              </p>
            </div>
            
            <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-6">
              <h3 className="font-semibold text-blue-800 mb-2">Getting Started:</h3>
              <ol className="text-left text-blue-700 space-y-1">
                <li>1. Upload PDF files containing drug information</li>
                <li>2. Wait for processing to complete</li>
                <li>3. Ask questions about the medications</li>
                <li>4. Get answers with citations from your documents</li>
              </ol>
            </div>

            <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
              <p className="text-yellow-800 text-sm">
                <strong>Disclaimer:</strong> This tool provides information from uploaded 
                drug documentation only. Always consult healthcare professionals for 
                medical advice and decisions.
              </p>
            </div>
          </div>
        </div>
      )}

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((message) => (
          <div key={message.id} className="fade-in">
            <div className={`flex gap-3 p-4 rounded-lg border ${getMessageBgColor(message.role)}`}>
              <div className="flex-shrink-0">
                {getMessageIcon(message.role)}
              </div>
              
              <div className="flex-1 min-w-0">
                <div className="flex items-center gap-2 mb-2">
                  <span className="font-medium text-gray-800 capitalize">
                    {message.role === 'assistant' ? 'Drug Information Assistant' : 
                     message.role === 'system' ? 'System' : 'You'}
                  </span>
                  <span className="text-xs text-gray-500">
                    {new Date(message.timestamp).toLocaleTimeString()}
                  </span>
                </div>
                
                <div className="prose prose-sm max-w-none">
                  {message.role === 'system' ? (
                    <p className="text-gray-700">{message.content}</p>
                  ) : (
                    <ReactMarkdown className="text-gray-800">
                      {message.content}
                    </ReactMarkdown>
                  )}
                </div>

                {/* Citations */}
                {message.citations && message.citations.length > 0 && (
                  <div className="mt-4">
                    <h4 className="text-sm font-medium text-gray-700 mb-2">
                      Sources:
                    </h4>
                    <div className="space-y-2">
                      {message.citations.map((citation, index) => (
                        <CitationCard
                          key={index}
                          citation={citation}
                          index={index + 1}
                        />
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          </div>
        ))}

        {/* Typing Indicator */}
        {isLoading && (
          <div className="fade-in">
            <div className="flex gap-3 p-4 rounded-lg border bg-white border-gray-200">
              <div className="flex-shrink-0">
                <Bot className="w-6 h-6 text-green-600" />
              </div>
              <div className="flex-1">
                <div className="flex items-center gap-2 mb-2">
                  <span className="font-medium text-gray-800">
                    Drug Information Assistant
                  </span>
                </div>
                <TypingIndicator />
              </div>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Input Form */}
      <div className="border-t border-gray-200 bg-white p-4">
        <form onSubmit={handleSubmit} className="flex gap-2">
          <div className="flex-1 relative">
            <textarea
              ref={inputRef}
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask about drug information, dosage, side effects, interactions..."
              className="w-full px-4 py-3 border border-gray-300 rounded-lg resize-none focus:ring-2 focus:ring-medical-500 focus:border-transparent"
              rows="2"
              disabled={isLoading}
            />
          </div>
          <button
            type="submit"
            disabled={!inputMessage.trim() || isLoading}
            className="px-6 py-3 bg-medical-600 text-white rounded-lg hover:bg-medical-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors flex items-center gap-2"
          >
            <Send className="w-4 h-4" />
            Send
          </button>
        </form>
        
        <p className="text-xs text-gray-500 mt-2 text-center">
          Press Enter to send, Shift+Enter for new line
        </p>
      </div>
    </div>
  );
};

export default ChatInterface;