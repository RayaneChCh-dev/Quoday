import axios from 'axios/dist/axios.js';
import * as SecureStore from 'expo-secure-store';

const API_URL = process.env.EXPO_PUBLIC_API_URL || 'http://localhost:3000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth token to requests
api.interceptors.request.use(
  async (config) => {
    const token = await SecureStore.getItemAsync('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Handle auth errors
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid
      await SecureStore.deleteItemAsync('authToken');
      // You could emit an event here to redirect to login
    }
    return Promise.reject(error);
  }
);

// Auth endpoints
export const authAPI = {
  googleSignIn: (idToken: string) =>
    api.post('/auth/google', { idToken }),
};

// User endpoints
export const userAPI = {
  getProfile: () => api.get('/user/profile'),
  updateProfile: (data: { firstName?: string; lastName?: string }) =>
    api.patch('/user/profile', data),
  updatePreferences: (preferences: string[]) =>
    api.patch('/user/preferences', { preferences }),
  updateNotifications: (data: {
    expoPushToken?: string;
    notificationTime?: string;
    notificationsOn?: boolean;
  }) => api.patch('/user/notifications', data),
};

// Quote endpoints
export const quotesAPI = {
  getTodayQuote: () => api.get('/quotes/today'),
  getCategories: () => api.get('/quotes/categories'),
};

// Favorites endpoints
export const favoritesAPI = {
  getAll: () => api.get('/favorites'),
  add: (data: { quoteText: string; author: string; category?: string }) =>
    api.post('/favorites', data),
  delete: (id: string) => api.delete(`/favorites/${id}`),
};

export default api;
