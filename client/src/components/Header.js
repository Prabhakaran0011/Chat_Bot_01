import React from 'react';
import { Menu, FileText, Activity } from 'lucide-react';

const Header = ({ onToggleSidebar, uploadedFilesCount }) => {
  return (
    <header className="bg-white border-b border-gray-200 px-4 py-3">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-4">
          <button
            onClick={onToggleSidebar}
            className="p-2 hover:bg-gray-100 rounded-lg transition-colors lg:hidden"
          >
            <Menu className="w-5 h-5" />
          </button>
          
          <div className="flex items-center gap-3">
            <div className="flex items-center justify-center w-10 h-10 bg-medical-100 rounded-lg">
              <Activity className="w-6 h-6 text-medical-600" />
            </div>
            <div>
              <h1 className="text-xl font-bold text-gray-800">
                Healthcare Drug Information Assistant
              </h1>
              <p className="text-sm text-gray-600">
                AI-powered drug information from your PDF documents
              </p>
            </div>
          </div>
        </div>

        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2 px-3 py-2 bg-gray-50 rounded-lg">
            <FileText className="w-4 h-4 text-gray-600" />
            <span className="text-sm text-gray-700">
              {uploadedFilesCount} {uploadedFilesCount === 1 ? 'document' : 'documents'}
            </span>
          </div>
          
          <div className="flex items-center gap-2">
            <div className="w-2 h-2 bg-green-500 rounded-full"></div>
            <span className="text-sm text-gray-600">Online</span>
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;