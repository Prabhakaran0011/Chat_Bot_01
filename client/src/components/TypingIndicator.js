import React from 'react';

const TypingIndicator = () => {
  return (
    <div className="flex items-center gap-1">
      <span className="text-gray-600 text-sm">Analyzing documents and generating response</span>
      <div className="flex gap-1 ml-2">
        <div className="typing-indicator"></div>
        <div className="typing-indicator"></div>
        <div className="typing-indicator"></div>
      </div>
    </div>
  );
};

export default TypingIndicator;