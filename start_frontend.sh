#!/bin/bash

# Healthcare Drug Information Chatbot - Frontend Startup Script

echo "💻 Starting Healthcare Drug Information Chatbot Frontend..."

# Check if we're in the right directory
if [ ! -f "client/package.json" ]; then
    echo "❌ Error: Please run this script from the Chat_Bot_01 root directory"
    exit 1
fi

# Navigate to client directory
cd client

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "📦 Installing Node.js dependencies..."
    npm install
fi

# Start the development server
echo "🚀 Starting React development server..."
echo "🌐 Frontend will be available at http://localhost:3000"
echo "🔗 Backend API calls will be proxied to http://localhost:12000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Set the port to 12001 to match the available host
PORT=12001 npm start