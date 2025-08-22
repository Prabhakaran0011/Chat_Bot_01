import React from 'react';
import { X, Plus, FileText, Trash2, Calendar } from 'lucide-react';

const Sidebar = ({ isOpen, onClose, uploadedFiles, onDeleteFile, onNewSession }) => {
  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  return (
    <>
      {/* Overlay */}
      {isOpen && (
        <div
          className="fixed inset-0 bg-black bg-opacity-50 z-40 lg:hidden"
          onClick={onClose}
        />
      )}

      {/* Sidebar */}
      <div className={`
        fixed lg:static inset-y-0 left-0 z-50 w-80 bg-white border-r border-gray-200 transform transition-transform duration-300 ease-in-out
        ${isOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'}
      `}>
        <div className="flex flex-col h-full">
          {/* Header */}
          <div className="flex items-center justify-between p-4 border-b border-gray-200">
            <h2 className="text-lg font-semibold text-gray-800">
              Session & Files
            </h2>
            <button
              onClick={onClose}
              className="p-2 hover:bg-gray-100 rounded-lg transition-colors lg:hidden"
            >
              <X className="w-5 h-5" />
            </button>
          </div>

          {/* New Session Button */}
          <div className="p-4 border-b border-gray-200">
            <button
              onClick={onNewSession}
              className="w-full flex items-center gap-2 px-4 py-3 bg-medical-600 text-white rounded-lg hover:bg-medical-700 transition-colors"
            >
              <Plus className="w-4 h-4" />
              New Session
            </button>
          </div>

          {/* Files Section */}
          <div className="flex-1 overflow-y-auto">
            <div className="p-4">
              <h3 className="text-sm font-medium text-gray-700 mb-3 flex items-center gap-2">
                <FileText className="w-4 h-4" />
                Uploaded Documents ({uploadedFiles.length})
              </h3>

              {uploadedFiles.length === 0 ? (
                <div className="text-center py-8">
                  <FileText className="w-12 h-12 text-gray-300 mx-auto mb-3" />
                  <p className="text-gray-500 text-sm">
                    No documents uploaded
                  </p>
                  <p className="text-gray-400 text-xs mt-1">
                    Upload PDF files to start chatting
                  </p>
                </div>
              ) : (
                <div className="space-y-3">
                  {uploadedFiles.map((file) => (
                    <div
                      key={file.file_id}
                      className="bg-gray-50 border border-gray-200 rounded-lg p-3 hover:shadow-sm transition-shadow"
                    >
                      <div className="flex items-start justify-between">
                        <div className="flex-1 min-w-0">
                          <div className="flex items-center gap-2 mb-2">
                            <FileText className="w-4 h-4 text-red-500 flex-shrink-0" />
                            <h4 className="text-sm font-medium text-gray-800 truncate">
                              {file.filename}
                            </h4>
                          </div>
                          
                          <div className="text-xs text-gray-500 space-y-1">
                            <div className="flex items-center gap-3">
                              <span>{file.pages} pages</span>
                              <span>{file.chunks} chunks</span>
                            </div>
                            <div className="flex items-center gap-1">
                              <Calendar className="w-3 h-3" />
                              <span>{formatDate(file.processed_at)}</span>
                            </div>
                          </div>
                        </div>
                        
                        <button
                          onClick={() => onDeleteFile(file.file_id)}
                          className="p-1 text-gray-400 hover:text-red-500 transition-colors"
                          title="Delete file"
                        >
                          <Trash2 className="w-4 h-4" />
                        </button>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>

          {/* Footer */}
          <div className="p-4 border-t border-gray-200 bg-gray-50">
            <div className="text-xs text-gray-600 space-y-2">
              <div className="flex items-center justify-between">
                <span>Session Status:</span>
                <div className="flex items-center gap-1">
                  <div className="w-2 h-2 bg-green-500 rounded-full"></div>
                  <span className="text-green-600">Active</span>
                </div>
              </div>
              
              <p className="text-gray-500">
                Your conversation and uploaded files are stored locally for this session.
              </p>
            </div>
          </div>
        </div>
      </div>
    </>
  );
};

export default Sidebar;