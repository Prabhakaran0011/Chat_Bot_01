# Healthcare Drug Information Chatbot

A full-stack application that extracts and answers questions from PDF drug labels, providing accurate, patient-specific advice with citations. The system uses AI to analyze drug documentation and provide contextual responses about dosage, administration, contraindications, side effects, and drug interactions.

## 🚀 Features

- **PDF Processing**: Extract text from drug labels and medication guides
- **AI-Powered Chat**: Context-aware responses using OpenAI GPT
- **Citation System**: Provides references from PDF pages for all answers
- **Session Management**: Remembers conversation context within sessions
- **File Management**: Upload, process, and manage multiple PDF documents
- **Responsive UI**: Modern React interface with real-time chat
- **Security**: Environment-based configuration and input validation

## 📋 Prerequisites

Before running this application, ensure you have:

- **Python 3.8+** installed
- **Node.js 16+** and npm installed
- **OpenAI API Key** (optional, system works with mock responses without it)

## 🏗️ Project Structure

```
Chat_Bot_01/
├── server/                 # Backend (FastAPI)
│   ├── main.py            # Main FastAPI application
│   ├── models/            # Pydantic data models
│   ├── services/          # Business logic services
│   └── requirements.txt   # Python dependencies
├── client/                # Frontend (React)
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── services/      # API service layer
│   │   └── App.js         # Main React app
│   ├── public/            # Static files
│   └── package.json       # Node.js dependencies
├── data/                  # Data storage
│   ├── uploads/           # Uploaded PDF files
│   ├── processed/         # Processed document data
│   ├── embeddings/        # Vector embeddings
│   ├── sessions/          # Chat session data
│   └── samples/           # Sample PDF files
├── utils/                 # Utility scripts
│   └── create_sample_pdfs.py  # Generate test PDFs
├── .env.example           # Environment variables template
└── README.md              # This file
```

## 🛠️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Chat_Bot_01
```

### 2. Set Up Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env file with your configuration
nano .env
```

**Required Environment Variables:**
```env
# OpenAI API Configuration (optional)
OPENAI_API_KEY=your_openai_api_key_here

# Server Configuration
HOST=0.0.0.0
PORT=12000
DEBUG=True
```

### 3. Backend Setup

```bash
# Navigate to server directory
cd server

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install Python dependencies
pip install -r requirements.txt

# Create necessary directories
mkdir -p ../data/{uploads,processed,embeddings,sessions}
```

### 4. Frontend Setup

```bash
# Navigate to client directory
cd ../client

# Install Node.js dependencies
npm install
```

### 5. Generate Sample PDFs (Optional)

```bash
# Navigate to utils directory
cd ../utils

# Generate sample drug information PDFs
python create_sample_pdfs.py
```

## 🚀 Running the Application

### Start the Backend Server

```bash
# From the server directory
cd server
source venv/bin/activate  # If using virtual environment
python main.py
```

The backend will start on `http://localhost:12000`

### Start the Frontend Development Server

```bash
# From the client directory (in a new terminal)
cd client
npm start
```

The frontend will start on `http://localhost:3000` and automatically proxy API requests to the backend.

### Access the Application

Open your browser and navigate to:
- **Frontend**: http://localhost:3000
- **Backend API Docs**: http://localhost:12000/docs (FastAPI automatic documentation)

## 📖 Usage Guide

### 1. Upload PDF Documents

1. Click the upload area in the right panel
2. Select PDF files containing drug information
3. Wait for processing to complete
4. Files will appear in the uploaded documents list

### 2. Ask Questions

Type questions about the uploaded drug information, such as:
- "What is the recommended dosage for lisinopril?"
- "What are the side effects of metformin?"
- "Are there any drug interactions with amoxicillin?"
- "What are the contraindications for this medication?"

### 3. Review Responses

- The AI will provide detailed answers based on your uploaded documents
- Citations will show which PDF and page the information came from
- Confidence scores indicate the relevance of each citation

### 4. Session Management

- Conversations are maintained within sessions
- Click "New Session" to start fresh
- Previous sessions and files are preserved

## 🔧 Configuration Options

### Backend Configuration (.env)

```env
# OpenAI API
OPENAI_API_KEY=your_key_here

# Server Settings
HOST=0.0.0.0
PORT=12000
DEBUG=True

# File Upload Limits
MAX_FILE_SIZE_MB=50
ALLOWED_FILE_TYPES=pdf

# Session Settings
SESSION_TIMEOUT_HOURS=24
MAX_SESSIONS_PER_USER=10

# AI Model Settings
EMBEDDING_MODEL=all-MiniLM-L6-v2
MAX_CHUNK_SIZE=500
SIMILARITY_THRESHOLD=0.3
```

### Frontend Configuration

The frontend automatically detects the backend URL. For production deployment, set:

```env
REACT_APP_API_URL=https://your-backend-domain.com
```

## 🧪 Testing

### Test with Sample PDFs

1. Use the generated sample PDFs in `data/samples/`
2. Upload them through the web interface
3. Try these example questions:
   - "What is lisinopril used for?"
   - "What is the starting dose of metformin?"
   - "What are the contraindications for amoxicillin?"

### API Testing

Use the FastAPI documentation at `http://localhost:12000/docs` to test API endpoints directly.

## 🔒 Security Considerations

- **API Keys**: Never commit API keys to version control
- **File Validation**: Only PDF files are accepted
- **Input Sanitization**: All user inputs are validated
- **CORS**: Configured for development (adjust for production)
- **File Size Limits**: Maximum 50MB per PDF file

## 🚨 Troubleshooting

### Common Issues

**Backend won't start:**
- Check if port 12000 is available
- Verify Python dependencies are installed
- Check .env file configuration

**Frontend can't connect to backend:**
- Ensure backend is running on port 12000
- Check CORS configuration
- Verify proxy settings in package.json

**PDF processing fails:**
- Ensure PDF files are not password-protected
- Check file size (must be under 50MB)
- Verify PDF contains extractable text

**OpenAI API errors:**
- Check API key validity
- Verify account has sufficient credits
- System works with mock responses if no API key

### Logs and Debugging

- Backend logs appear in the terminal where you started the server
- Frontend logs appear in the browser console
- Check `data/` directory for processed files and sessions

## 🔄 Development

### Adding New Features

1. **Backend**: Add new endpoints in `server/main.py`
2. **Frontend**: Create new components in `client/src/components/`
3. **Services**: Add business logic in `server/services/`

### Database Integration

Currently uses file-based storage. To add database support:

1. Install database dependencies (e.g., SQLAlchemy)
2. Create database models
3. Update services to use database instead of files

### Deployment

For production deployment:

1. Set `DEBUG=False` in .env
2. Configure proper CORS origins
3. Use production WSGI server (e.g., Gunicorn)
4. Build React app: `npm run build`
5. Serve React build files through web server

## 📝 API Documentation

### Main Endpoints

- `POST /api/upload-pdf` - Upload and process PDF files
- `POST /api/chat` - Send chat messages and get responses
- `GET /api/session/{session_id}` - Get session information
- `GET /api/files` - List uploaded files
- `DELETE /api/files/{file_id}` - Delete uploaded files

Full API documentation available at `http://localhost:12000/docs`

## ⚠️ Disclaimer

This tool provides information extracted from uploaded drug documentation only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult qualified healthcare professionals for medical decisions.

## 📄 License

This project is provided as-is for educational and development purposes.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the API documentation
3. Check existing issues in the repository
4. Create a new issue with detailed information

---

**Built with ❤️ using FastAPI, React, and OpenAI**