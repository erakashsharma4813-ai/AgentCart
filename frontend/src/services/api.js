import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Auth API
export const authAPI = {
  register: (data) => api.post('/auth/register', data),
  login: (data) => api.post('/auth/login', data),
  getCurrentUser: () => api.get('/auth/me'),
};

// Products API
export const productsAPI = {
  getAll: () => api.get('/products'),
  getById: (id) => api.get(`/products/${id}`),
  create: (data) => api.post('/products', data),
  importExcel: (file) => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post('/products/import-excel', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
  },
  update: (id, data) => api.put(`/products/${id}`, data),
  delete: (id) => api.delete(`/products/${id}`),
};

// AI API
export const aiAPI = {
  generateListing: (productId) => api.post(`/ai/generate-listing/${productId}`),
  generateInstagramPost: (data) => api.post('/ai/generate-instagram-post', data),
  validateProduct: (productId) => api.post(`/ai/validate-product/${productId}`),
};

// Workflow API
export const workflowAPI = {
  start: (data) => api.post('/workflow/start', data),
  approveAction: (workflowId, stepId, data) =>
    api.post(`/workflow/approve-action?workflow_id=${workflowId}&step_id=${stepId}`, data),
  getStatus: (workflowId) => api.get(`/workflow/status/${workflowId}`),
};

// Reports API
export const reportsAPI = {
  downloadExcel: (productIds) =>
    api.get(`/reports/excel?product_ids=${productIds.join(',')}`, {
      responseType: 'blob',
    }),
  sendEmail: (productIds) => api.post('/reports/email', productIds),
  getWhatsAppMessage: (productIds) => api.post('/reports/whatsapp-message', productIds),
};

// Marketplace API
export const marketplaceAPI = {
  prepareListing: (productId) =>
    api.post(`/marketplace/amazon/prepare-listing?product_id=${productId}`),
  submitListing: (productId) =>
    api.post(`/marketplace/amazon/submit-listing?product_id=${productId}`),
};

export default api;
