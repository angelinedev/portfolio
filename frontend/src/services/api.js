import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API_BASE = `${BACKEND_URL}/api`;

// Create axios instance with default config
const api = axios.create({
  baseURL: API_BASE,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error.response?.data || error.message);
    return Promise.reject(error);
  }
);

// Portfolio API
export const portfolioAPI = {
  // Get complete portfolio data
  getPortfolio: async () => {
    try {
      const response = await api.get('/portfolio');
      return response.data;
    } catch (error) {
      throw new Error(`Failed to fetch portfolio: ${error.message}`);
    }
  },

  // Update portfolio data
  updatePortfolio: async (portfolioData) => {
    try {
      const response = await api.put('/portfolio', portfolioData);
      return response.data;
    } catch (error) {
      throw new Error(`Failed to update portfolio: ${error.message}`);
    }
  },

  // Get skills only
  getSkills: async () => {
    try {
      const response = await api.get('/portfolio/skills');
      return response.data.skills;
    } catch (error) {
      throw new Error(`Failed to fetch skills: ${error.message}`);
    }
  },

  // Get projects only
  getProjects: async () => {
    try {
      const response = await api.get('/portfolio/projects');
      return response.data.projects;
    } catch (error) {
      throw new Error(`Failed to fetch projects: ${error.message}`);
    }
  },

  // Get experience only
  getExperience: async () => {
    try {
      const response = await api.get('/portfolio/experience');
      return response.data.experience;
    } catch (error) {
      throw new Error(`Failed to fetch experience: ${error.message}`);
    }
  },
};

// Contact API
export const contactAPI = {
  // Submit contact form
  submitMessage: async (messageData) => {
    try {
      const response = await api.post('/contact', messageData);
      return response.data;
    } catch (error) {
      throw new Error(`Failed to send message: ${error.response?.data?.detail || error.message}`);
    }
  },

  // Get all messages (admin)
  getMessages: async () => {
    try {
      const response = await api.get('/contact/messages');
      return response.data;
    } catch (error) {
      throw new Error(`Failed to fetch messages: ${error.message}`);
    }
  },

  // Update message status
  updateMessageStatus: async (messageId, status) => {
    try {
      const response = await api.put(`/contact/messages/${messageId}?status=${status}`);
      return response.data;
    } catch (error) {
      throw new Error(`Failed to update message status: ${error.message}`);
    }
  },
};

// Health check
export const healthAPI = {
  check: async () => {
    try {
      const response = await api.get('/');
      return response.data;
    } catch (error) {
      throw new Error(`Health check failed: ${error.message}`);
    }
  },
};

export default api;