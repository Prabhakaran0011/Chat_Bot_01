import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:12000';

class ChatService {
  constructor() {
    this.api = axios.create({
      baseURL: API_BASE_URL,
      timeout: 60000, // 60 seconds for LLM responses
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add response interceptor for error handling
    this.api.interceptors.response.use(
      (response) => response,
      (error) => {
        console.error('API Error:', error);
        
        if (error.response) {
          // Server responded with error status
          throw new Error(error.response.data.detail || 'Server error occurred');
        } else if (error.request) {
          // Request was made but no response received
          throw new Error('No response from server. Please check your connection.');
        } else {
          // Something else happened
          throw new Error('Request failed: ' + error.message);
        }
      }
    );
  }

  async sendMessage(messageData) {
    try {
      const response = await this.api.post('/api/chat', messageData);
      return response.data;
    } catch (error) {
      throw error;
    }
  }

  async getSession(sessionId) {
    try {
      const response = await this.api.get(`/api/session/${sessionId}`);
      return response.data;
    } catch (error) {
      throw error;
    }
  }

  async deleteSession(sessionId) {
    try {
      const response = await this.api.delete(`/api/session/${sessionId}`);
      return response.data;
    } catch (error) {
      throw error;
    }
  }

  async healthCheck() {
    try {
      const response = await this.api.get('/');
      return response.data;
    } catch (error) {
      throw error;
    }
  }
}

export const chatService = new ChatService();