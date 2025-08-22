#!/bin/bash

# Healthcare Drug Information Chatbot - Backend Startup Script

echo "🏥 Starting Healthcare Drug Information Chatbot Backend..."

# Check if we're in the right directory
if [ ! -f "server/main.py" ]; then
    echo "❌ Error: Please run this script from the Chat_Bot_01 root directory"
    exit 1
fi

# Create data directories if they don't exist
echo "📁 Creating data directories..."
mkdir -p data/{uploads,processed,embeddings,sessions}

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found. Copying from .env.example..."
    cp .env.example .env
    echo "📝 Please edit .env file with your configuration (especially OPENAI_API_KEY)"
fi

# Navigate to server directory
cd server

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "🐍 Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install/upgrade dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Start the server
echo "🚀 Starting FastAPI server on http://localhost:12000"
echo "📚 API Documentation will be available at http://localhost:12000/docs"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python main.py