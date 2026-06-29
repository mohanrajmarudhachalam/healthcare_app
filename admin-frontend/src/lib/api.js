import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
export const API = `${BACKEND_URL}/api`;

const ADMIN_KEY = 'aevum.admin_token';

export const getAdminToken = () => localStorage.getItem(ADMIN_KEY) || '';
export const setAdminToken = (t) => {
  if (t) localStorage.setItem(ADMIN_KEY, t);
  else localStorage.removeItem(ADMIN_KEY);
};

export const adminLogin = async (password) => {
  const { data } = await axios.post(`${API}/admin/login`, { password });
  setAdminToken(data.token);
  return data.token;
};

const headers = () => ({ headers: { 'X-Admin-Token': getAdminToken() } });

export const adminListBookings = async ({ status, q } = {}) => {
  const { data } = await axios.get(`${API}/admin/bookings`, {
    ...headers(),
    params: { status, q },
  });
  return data;
};

export const adminUpdateStatus = async (id, status) => {
  const { data } = await axios.patch(
    `${API}/admin/bookings/${id}/status`,
    { status },
    headers()
  );
  return data;
};

export const adminStats = async () => {
  const { data } = await axios.get(`${API}/admin/stats`, headers());
  return data;
};
