import React, { useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, File, Trash2, FileText, Clock } from 'lucide-react';

const FileUpload = ({ onFileUpload, isLoading, uploadedFiles }) => {
  const onDrop = useCallback((acceptedFiles) => {
    acceptedFiles.forEach((file) => {
      if (file.type === 'application/pdf') {
        onFileUpload(file);
      }
    });
  }, [onFileUpload]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf']
    },
    multiple: true,
    disabled: isLoading
  });

  const formatFileSize = (bytes) => {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  return (
    <div className="h-full flex flex-col">
      {/* Header */}
      <div className="p-4 border-b border-gray-200">
        <h3 className="text-lg font-semibold text-gray-800 flex items-center gap-2">
          <FileText className="w-5 h-5" />
          Drug Documents
        </h3>
        <p className="text-sm text-gray-600 mt-1">
          Upload PDF files containing drug information
        </p>
      </div>

      {/* Upload Area */}
      <div className="p-4">
        <div
          {...getRootProps()}
          className={`
            border-2 border-dashed rounded-lg p-6 text-center cursor-pointer transition-colors
            ${isDragActive 
              ? 'border-medical-400 bg-medical-50' 
              : 'border-gray-300 hover:border-medical-400 hover:bg-gray-50'
            }
            ${isLoading ? 'opacity-50 cursor-not-allowed' : ''}
          `}
        >
          <input {...getInputProps()} />
          
          <Upload className={`w-8 h-8 mx-auto mb-3 ${
            isDragActive ? 'text-medical-500' : 'text-gray-400'
          }`} />
          
          {isDragActive ? (
            <p className="text-medical-600 font-medium">
              Drop PDF files here...
            </p>
          ) : (
            <div>
              <p className="text-gray-600 font-medium mb-1">
                Drop PDF files here or click to browse
              </p>
              <p className="text-xs text-gray-500">
                Only PDF files are supported
              </p>
            </div>
          )}
        </div>

        {isLoading && (
          <div className="mt-4 p-3 bg-blue-50 border border-blue-200 rounded-lg">
            <div className="flex items-center gap-2">
              <Clock className="w-4 h-4 text-blue-600 animate-spin" />
              <span className="text-blue-800 text-sm">Processing PDF...</span>
            </div>
          </div>
        )}
      </div>

      {/* Uploaded Files List */}
      <div className="flex-1 overflow-y-auto">
        <div className="p-4">
          <h4 className="text-sm font-medium text-gray-700 mb-3">
            Uploaded Files ({uploadedFiles.length})
          </h4>
          
          {uploadedFiles.length === 0 ? (
            <div className="text-center py-8">
              <File className="w-12 h-12 text-gray-300 mx-auto mb-3" />
              <p className="text-gray-500 text-sm">
                No files uploaded yet
              </p>
              <p className="text-gray-400 text-xs mt-1">
                Upload PDF files to get started
              </p>
            </div>
          ) : (
            <div className="space-y-3">
              {uploadedFiles.map((file) => (
                <FileCard
                  key={file.file_id}
                  file={file}
                  onDelete={() => {/* Handle delete */}}
                />
              ))}
            </div>
          )}
        </div>
      </div>

      {/* Instructions */}
      <div className="p-4 border-t border-gray-200 bg-gray-50">
        <div className="text-xs text-gray-600 space-y-1">
          <p><strong>Supported content:</strong></p>
          <ul className="list-disc list-inside space-y-1 ml-2">
            <li>Drug labels and prescribing information</li>
            <li>Medication guides and patient information</li>
            <li>Clinical trial data and safety information</li>
            <li>Drug interaction and contraindication data</li>
          </ul>
        </div>
      </div>
    </div>
  );
};

const FileCard = ({ file, onDelete }) => {
  return (
    <div className="bg-white border border-gray-200 rounded-lg p-3 hover:shadow-sm transition-shadow">
      <div className="flex items-start justify-between">
        <div className="flex-1 min-w-0">
          <div className="flex items-center gap-2 mb-1">
            <FileText className="w-4 h-4 text-red-500 flex-shrink-0" />
            <h5 className="text-sm font-medium text-gray-800 truncate">
              {file.filename}
            </h5>
          </div>
          
          <div className="text-xs text-gray-500 space-y-1">
            <div className="flex items-center gap-4">
              <span>{file.pages} pages</span>
              <span>{file.chunks} chunks</span>
            </div>
            <div>
              Processed {formatDate(file.processed_at)}
            </div>
          </div>
        </div>
        
        <button
          onClick={onDelete}
          className="p-1 text-gray-400 hover:text-red-500 transition-colors"
          title="Delete file"
        >
          <Trash2 className="w-4 h-4" />
        </button>
      </div>
    </div>
  );
};

const formatDate = (dateString) => {
  return new Date(dateString).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  });
};

export default FileUpload;