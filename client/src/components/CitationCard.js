import React from 'react';
import { FileText, ExternalLink } from 'lucide-react';

const CitationCard = ({ citation, index }) => {
  const getConfidenceColor = (confidence) => {
    if (confidence >= 0.8) return 'text-green-600 bg-green-50';
    if (confidence >= 0.6) return 'text-yellow-600 bg-yellow-50';
    return 'text-red-600 bg-red-50';
  };

  const getConfidenceLabel = (confidence) => {
    if (confidence >= 0.8) return 'High';
    if (confidence >= 0.6) return 'Medium';
    return 'Low';
  };

  return (
    <div className="bg-gray-50 border border-gray-200 rounded-lg p-3 text-sm">
      <div className="flex items-start justify-between mb-2">
        <div className="flex items-center gap-2">
          <span className="flex items-center justify-center w-5 h-5 bg-medical-100 text-medical-700 rounded-full text-xs font-medium">
            {index}
          </span>
          <div className="flex items-center gap-1 text-gray-600">
            <FileText className="w-3 h-3" />
            <span className="font-medium">{citation.filename}</span>
            <span>• Page {citation.page}</span>
          </div>
        </div>
        
        <div className={`px-2 py-1 rounded-full text-xs font-medium ${getConfidenceColor(citation.confidence)}`}>
          {getConfidenceLabel(citation.confidence)}
        </div>
      </div>
      
      <p className="text-gray-700 leading-relaxed">
        "{citation.text}"
      </p>
      
      <div className="flex items-center justify-between mt-2 pt-2 border-t border-gray-200">
        <span className="text-xs text-gray-500">
          Relevance: {Math.round(citation.confidence * 100)}%
        </span>
        <button className="flex items-center gap-1 text-xs text-medical-600 hover:text-medical-700">
          <ExternalLink className="w-3 h-3" />
          View in document
        </button>
      </div>
    </div>
  );
};

export default CitationCard;