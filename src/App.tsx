import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import Layout from './layouts/Layout';
import Login from './pages/Login';
import AdminDashboard from './pages/AdminDashboard';

import NewAnalysis from './pages/NewAnalysis';
import Analysis from './pages/Analysis';
import Dashboard from './pages/Dashboard';
import FraudReport from './pages/FraudReport';
import WarningSystem from './pages/WarningSystem';
import CamSuccess from './pages/CamSuccess';
import History from './pages/History';
import Home from './pages/Home';
import Register from './pages/Register';

function RootRedirect() {
  const { role } = useAuth();
  if (!role) return <Navigate to="/login" replace />;
  if (role === 'admin') return <Navigate to="/admin" replace />;
  return <Navigate to="/analyst/portfolio" replace />;
}

function App() {
  return (
    <Router>
      <AuthProvider>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          
          {/* Protected Routes with Sidebar Layout */}
          <Route element={<Layout />}>
            <Route path="/portal" element={<RootRedirect />} />
            
            {/* Analyst Routes */}
            <Route path="/analyst/portfolio" element={<History />} />
            <Route path="/history" element={<Navigate to="/analyst/portfolio" replace />} />
            <Route path="/analyst/new" element={<NewAnalysis />} />
            <Route path="/new-analysis" element={<Navigate to="/analyst/new" replace />} />
            <Route path="/ews" element={<WarningSystem />} />
            <Route path="/warning-system" element={<Navigate to="/ews" replace />} />
            
            {/* Analysis sub-views (Used by Analyst but also Admin if they click through) */}
            <Route path="/analysis" element={<Analysis />} />
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/fraud-report" element={<FraudReport />} />
            <Route path="/cam-success" element={<CamSuccess />} />

            {/* Admin Routes */}
            <Route path="/admin" element={<AdminDashboard />} />
            <Route path="/admin/*" element={<AdminDashboard />} />
          </Route>
        </Routes>
      </AuthProvider>
    </Router>
  );
}

export default App;
