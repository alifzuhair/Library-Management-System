import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
});

export const catalogService = {
  search: async (query) => {
    const response = await api.get(`/catalog/search?q=${encodeURIComponent(query)}`);
    return response.data;
  },
  getAll: async () => {
    const response = await api.get('/catalog/books');
    return response.data;
  }
};

export default api;
