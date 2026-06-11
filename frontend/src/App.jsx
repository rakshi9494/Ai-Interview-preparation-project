import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useNavigate, useLocation } from 'react-router-dom';
import { 
  LayoutDashboard, BookOpen, MessageSquare, 
  ShieldAlert, LogOut, Code, User as UserIcon, LogIn
} from 'lucide-react';
import apiClient from './config';

// Import Pages (to be written)
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import QuestionsList from './pages/QuestionsList';
import CodingPractice from './pages/CodingPractice';
import MockInterview from './pages/MockInterview';
import AdminDashboard from './pages/AdminDashboard';

function Sidebar({ user, onLogout }) {
  const location = useLocation();
  const activeClass = (path) => location.pathname === path ? 'active' : '';

  return (
    <aside className="sidebar">
      <Link to="/" className="logo">
        <div className="logo-icon">AI</div>
        <span className="logo-text">PrepPlatform</span>
      </Link>

      <ul className="nav-links">
        {user ? (
          <>
            <li className={`nav-item ${activeClass('/')}`}>
              <Link to="/">
                <LayoutDashboard size={20} />
                <span className="nav-label">Dashboard</span>
              </Link>
            </li>
            <li className={`nav-item ${activeClass('/questions')}`}>
              <Link to="/questions">
                <BookOpen size={20} />
                <span className="nav-label">Questions</span>
              </Link>
            </li>
            <li className={`nav-item ${activeClass('/mock-interview')}`}>
              <Link to="/mock-interview">
                <MessageSquare size={20} />
                <span className="nav-label">Mock Interview</span>
              </Link>
            </li>
            {user.role === 'admin' && (
              <li className={`nav-item ${activeClass('/admin')}`}>
                <Link to="/admin">
                  <ShieldAlert size={20} />
                  <span className="nav-label">Admin Control</span>
                </Link>
              </li>
            )}
          </>
        ) : (
          <>
            <li className={`nav-item ${activeClass('/login')}`}>
              <Link to="/login">
                <LogIn size={20} />
                <span className="nav-label">Login</span>
              </Link>
            </li>
            <li className={`nav-item ${activeClass('/register')}`}>
              <Link to="/register">
                <UserIcon size={20} />
                <span className="nav-label">Register</span>
              </Link>
            </li>
          </>
        )}
      </ul>

      {user && (
        <div className="sidebar-footer">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '1rem' }}>
            <div style={{
              width: 32, height: 32, borderRadius: '50%', 
              background: 'linear-gradient(135deg, #6366f1, #a855f7)',
              display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 'bold',
              color: 'white'
            }}>
              {user.name.charAt(0).toUpperCase()}
            </div>
            <div className="logo-text" style={{ fontSize: '0.85rem' }}>
              <p style={{ fontWeight: 600, color: 'white' }}>{user.name}</p>
              <p style={{ color: '#9ca3af', fontSize: '0.75rem' }}>{user.role}</p>
            </div>
          </div>
          <button 
            onClick={onLogout} 
            className="btn btn-secondary" 
            style={{ width: '100%', padding: '0.5rem', fontSize: '0.85rem' }}
          >
            <LogOut size={16} />
            <span className="nav-label">Log Out</span>
          </button>
        </div>
      )}
    </aside>
  );
}

function MainApp() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();
  const location = useLocation();


  useEffect(() => {
    checkUserSession();
  }, []);

  const checkUserSession = async () => {
    const token = localStorage.getItem('accessToken');
    if (!token) {
      setLoading(false);
      // Redirect to login if user is accessing protected routes
      if (location.pathname !== '/login' && location.pathname !== '/register') {
        navigate('/login');
      }
      return;
    }

    try {
      const res = await apiClient.get('/auth/profile/');
      setUser(res.data);
    } catch (err) {
      console.error('Session verification failed', err);
      localStorage.clear();
      if (location.pathname !== '/register') {
        navigate('/login');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    localStorage.clear();
    setUser(null);
    navigate('/login');
  };

  if (loading) {
    return (
      <div style={{
        display: 'flex', height: '100vh', width: '100vw', 
        alignItems: 'center', justifyContent: 'center', backgroundColor: '#0b0f19'
      }}>
        <div style={{ color: '#6366f1', fontSize: '1.25rem', fontFamily: 'Outfit' }}>
          Loading AI Platform...
        </div>
      </div>
    );
  }

  return (
    <div className="app-container">
      <Sidebar user={user} onLogout={handleLogout} />
      <main className="main-content">
        <Routes>
          <Route path="/login" element={<Login onLoginSuccess={checkUserSession} />} />
          <Route path="/register" element={<Register />} />
          <Route path="/" element={<Dashboard user={user} />} />
          <Route path="/questions" element={<QuestionsList />} />
          <Route path="/practice/:id" element={<CodingPractice />} />
          <Route path="/mock-interview" element={<MockInterview />} />
          <Route path="/admin" element={<AdminDashboard user={user} />} />
        </Routes>
      </main>
    </div>
  );
}

export default function App() {
  return (
    <Router>
      <MainApp />
    </Router>
  );
}
