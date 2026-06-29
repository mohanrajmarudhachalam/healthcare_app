import React, { useState } from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import AdminLogin from './pages/AdminLogin';
import AdminLayout from './pages/AdminLayout';
import Overview from './pages/Overview';
import Bookings from './pages/Bookings';
import { getAdminToken, setAdminToken } from './lib/api';

export default function App() {
  const [token, setToken] = useState(getAdminToken());

  const onLoggedIn = (t) => {
    setAdminToken(t);
    setToken(t);
  };
  const onSignOut = () => {
    setAdminToken(null);
    setToken('');
  };

  if (!token) return <AdminLogin onLoggedIn={onLoggedIn} />;

  return (
    <BrowserRouter>
      <Routes>
        <Route element={<AdminLayout onSignOut={onSignOut} />}>
          <Route path="/" element={<Overview />} />
          <Route path="/bookings" element={<Bookings />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
