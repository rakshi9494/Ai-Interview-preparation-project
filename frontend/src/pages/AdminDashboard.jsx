import React, { useState, useEffect } from 'react';
import { Users, Activity, BarChart, PlusCircle, Trash, Clipboard, RefreshCw, FileText } from 'lucide-react';
import apiClient from '../config';

export default function AdminDashboard({ user }) {
  const [analytics, setAnalytics] = useState(null);
  const [questions, setQuestions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  // Form states for creating a question
  const [showAddForm, setShowAddForm] = useState(false);
  const [newTitle, setNewTitle] = useState('');
  const [newTopic, setNewTopic] = useState('Python');
  const [newDifficulty, setNewDifficulty] = useState('Easy');
  const [newType, setNewType] = useState('coding');
  const [newDescription, setNewDescription] = useState('');
  const [newAnswer, setNewAnswer] = useState('');
  const [newTestCases, setNewTestCases] = useState('[\n  {"input": "", "output": ""}\n]');

  useEffect(() => {
    fetchAdminData();
  }, []);

  const fetchAdminData = async () => {
    setLoading(true);
    try {
      const analyticsRes = await apiClient.get('/analytics/');
      const questionsRes = await apiClient.get('/questions/');
      
      setAnalytics(analyticsRes.data.admin_stats);
      setQuestions(questionsRes.data);
    } catch (err) {
      console.error(err);
      alert('Error fetching admin data. Please ensure you are logged in as admin.');
    } finally {
      setLoading(false);
    }
  };

  const handleAddQuestion = async (e) => {
    e.preventDefault();
    setRefreshing(true);

    let parsedTestCases = [];
    try {
      if (newType === 'coding') {
        parsedTestCases = JSON.parse(newTestCases);
      }
    } catch (err) {
      alert('Invalid JSON in test cases block. Please correct it.');
      setRefreshing(false);
      return;
    }

    try {
      await apiClient.post('/questions/', {
        title: newTitle,
        description: newDescription,
        topic: newTopic,
        difficulty: newDifficulty,
        question_type: newType,
        test_cases: parsedTestCases,
        answer: newAnswer
      });

      alert('Question added successfully!');
      
      // Reset form
      setNewTitle('');
      setNewDescription('');
      setNewAnswer('');
      setNewTestCases('[\n  {"input": "", "output": ""}\n]');
      setShowAddForm(false);

      // Refresh list
      fetchAdminData();
    } catch (err) {
      console.error(err);
      alert('Failed to add question. Please check constraints.');
    } finally {
      setRefreshing(false);
    }
  };

  const handleDeleteQuestion = async (id) => {
    if (!window.confirm('Are you sure you want to delete this question?')) return;
    
    try {
      await apiClient.delete(`/questions/${id}/`);
      setQuestions(questions.filter(q => q.id !== id));
      alert('Question deleted.');
    } catch (err) {
      console.error(err);
      alert('Failed to delete question.');
    }
  };

  if (loading) return <div style={{ color: '#9ca3af', padding: '2rem' }}>Loading Admin Panel...</div>;

  return (
    <div>
      <div style={{ marginBottom: '2.5rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <h1 style={{ fontSize: '2.25rem', fontFamily: 'Outfit', fontWeight: 700, marginBottom: '0.5rem' }}>
            System Administration Panel
          </h1>
          <p style={{ color: '#9ca3af' }}>
            Monitor user actions, analyze popular solving topics, and configure question sheets.
          </p>
        </div>
        <button 
          className="btn btn-primary"
          onClick={() => setShowAddForm(!showAddForm)}
        >
          <PlusCircle size={18} />
          {showAddForm ? 'View Statistics' : 'Add New Question'}
        </button>
      </div>

      {showAddForm ? (
        /* Create Question Form */
        <div className="glass-panel" style={{ padding: '2.5rem', maxWidth: '720px', margin: '0 auto' }}>
          <h3 style={{ fontSize: '1.25rem', fontFamily: 'Outfit', color: 'white', marginBottom: '1.5rem' }}>
            Configure New Interview Question
          </h3>

          <form onSubmit={handleAddQuestion}>
            <div className="form-group">
              <label className="form-label">Question Title</label>
              <input 
                type="text" 
                className="form-input" 
                placeholder="e.g. Reverse an Array"
                value={newTitle}
                onChange={(e) => setNewTitle(e.target.value)}
                required
              />
            </div>

            <div style={{ display: 'flex', gap: '1.5rem', flexWrap: 'wrap', marginBottom: '1rem' }}>
              <div className="form-group" style={{ flex: 1, minWidth: '180px' }}>
                <label className="form-label">Category Topic</label>
                <select 
                  className="form-input"
                  style={{ background: '#0b0f19' }}
                  value={newTopic}
                  onChange={(e) => setNewTopic(e.target.value)}
                >
                  <option value="Python">Python</option>
                  <option value="Django">Django</option>
                  <option value="React">React</option>
                  <option value="JavaScript">JavaScript</option>
                  <option value="SQL">SQL</option>
                  <option value="Data Structures">Data Structures</option>
                  <option value="Algorithms">Algorithms</option>
                  <option value="Aptitude">Aptitude</option>
                  <option value="Reasoning">Reasoning</option>
                  <option value="English">English</option>
                </select>
              </div>

              <div className="form-group" style={{ flex: 1, minWidth: '180px' }}>
                <label className="form-label">Difficulty Level</label>
                <select 
                  className="form-input"
                  style={{ background: '#0b0f19' }}
                  value={newDifficulty}
                  onChange={(e) => setNewDifficulty(e.target.value)}
                >
                  <option value="Easy">Easy</option>
                  <option value="Medium">Medium</option>
                  <option value="Hard">Hard</option>
                </select>
              </div>

              <div className="form-group" style={{ flex: 1, minWidth: '180px' }}>
                <label className="form-label">Question Type</label>
                <select 
                  className="form-input"
                  style={{ background: '#0b0f19' }}
                  value={newType}
                  onChange={(e) => setNewType(e.target.value)}
                >
                  <option value="coding">Coding Challenge</option>
                  <option value="multiple_choice">Quiz / MCQ</option>
                  <option value="text">Conceptual Text Q&A</option>
                </select>
              </div>
            </div>

            <div className="form-group">
              <label className="form-label">Problem Description</label>
              <textarea 
                className="form-input" 
                rows={5}
                placeholder="Detail the question context, input format, and output constraints..."
                value={newDescription}
                onChange={(e) => setNewDescription(e.target.value)}
                required
              />
            </div>

            {newType === 'coding' && (
              <div className="form-group">
                <label className="form-label">Test Cases (JSON List)</label>
                <textarea 
                  className="form-input" 
                  rows={4}
                  style={{ fontFamily: 'monospace' }}
                  value={newTestCases}
                  onChange={(e) => setNewTestCases(e.target.value)}
                />
                <span style={{ fontSize: '0.75rem', color: '#9ca3af' }}>Must be formatted as: <code>{"[{\"input\": \"abc\", \"output\": \"cba\"}]"}</code></span>
              </div>
            )}

            <div className="form-group">
              <label className="form-label">Reference Answer / Code Stub</label>
              <textarea 
                className="form-input" 
                rows={5}
                style={{ fontFamily: 'monospace' }}
                placeholder="Default solution template or correct conceptual answer..."
                value={newAnswer}
                onChange={(e) => setNewAnswer(e.target.value)}
              />
            </div>

            <button 
              type="submit" 
              className="btn btn-primary" 
              style={{ width: '100%', marginTop: '1rem' }}
              disabled={refreshing}
            >
              {refreshing ? 'Creating...' : 'Submit Question'}
            </button>
          </form>
        </div>
      ) : (
        /* Statistics View */
        <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
          
          {/* Admin KPI row */}
          <div className="dashboard-grid">
            <div className="glass-panel dashboard-card">
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                <span className="card-title">Total Candidates</span>
                <Users size={20} color="#6366f1" />
              </div>
              <div className="card-value">{analytics?.total_users}</div>
            </div>

            <div className="glass-panel dashboard-card">
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                <span className="card-title">Active Solvers (30d)</span>
                <Activity size={20} color="#10b981" />
              </div>
              <div className="card-value">{analytics?.active_users}</div>
            </div>

            <div className="glass-panel dashboard-card">
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                <span className="card-title">Configured Tasks</span>
                <Clipboard size={20} color="#a855f7" />
              </div>
              <div className="card-value">{questions.length}</div>
            </div>
          </div>

          <div style={{ display: 'flex', gap: '2rem', flexWrap: 'wrap' }}>
            
            {/* User Activity List */}
            <div className="glass-panel" style={{ flex: '2', minWidth: '350px', padding: '2rem' }}>
              <h3 style={{ fontSize: '1.2rem', fontFamily: 'Outfit', marginBottom: '1.5rem', color: 'white' }}>
                Candidate Performance Reports
              </h3>
              
              <div style={{ overflowX: 'auto' }}>
                <table className="premium-table">
                  <thead>
                    <tr>
                      <th>Candidate</th>
                      <th>Email</th>
                      <th>Submissions</th>
                      <th>Accuracy</th>
                      <th>Joined On</th>
                    </tr>
                  </thead>
                  <tbody>
                    {analytics?.users_report.map((u) => (
                      <tr key={u.id}>
                        <td style={{ fontWeight: 600 }}>{u.name}</td>
                        <td style={{ color: '#9ca3af' }}>{u.email}</td>
                        <td>{u.total_submissions} attempts</td>
                        <td>
                          <span style={{ color: u.accuracy >= 70 ? '#10b981' : '#ef4444', fontWeight: 'bold' }}>
                            {u.accuracy}%
                          </span>
                        </td>
                        <td style={{ color: '#9ca3af' }}>{u.created_at}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>

            {/* Most Solved Topics */}
            <div className="glass-panel" style={{ flex: '1', minWidth: '280px', padding: '2rem' }}>
              <h3 style={{ fontSize: '1.2rem', fontFamily: 'Outfit', marginBottom: '1.5rem', color: 'white' }}>
                Top Practiced Topics
              </h3>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
                {analytics?.most_solved_topics.map((t, idx) => (
                  <div key={idx} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '0.75rem 1rem', background: 'rgba(255, 255, 255, 0.02)', borderRadius: '8px', border: '1px solid rgba(255,255,255,0.04)' }}>
                    <span style={{ fontWeight: 500 }}>{t.topic}</span>
                    <span className="badge badge-easy" style={{ fontSize: '0.85rem' }}>
                      {t.solved_count} Solves
                    </span>
                  </div>
                ))}
                {analytics?.most_solved_topics.length === 0 && (
                  <p style={{ color: '#9ca3af', fontSize: '0.85rem' }}>No code has been solved yet.</p>
                )}
              </div>
            </div>

          </div>

          {/* Question List Administration CRUD */}
          <div className="glass-panel" style={{ padding: '2rem' }}>
            <h3 style={{ fontSize: '1.25rem', fontFamily: 'Outfit', color: 'white', marginBottom: '1.5rem' }}>
              Manage Question Repositories
            </h3>

            <div style={{ overflowX: 'auto' }}>
              <table className="premium-table">
                <thead>
                  <tr>
                    <th>Title</th>
                    <th>Topic</th>
                    <th>Difficulty</th>
                    <th>Type</th>
                    <th>Created At</th>
                    <th>Action</th>
                  </tr>
                </thead>
                <tbody>
                  {questions.map((q) => (
                    <tr key={q.id}>
                      <td style={{ fontWeight: 600 }}>{q.title}</td>
                      <td>{q.topic}</td>
                      <td>
                        <span className={`badge badge-${q.difficulty.toLowerCase()}`}>
                          {q.difficulty}
                        </span>
                      </td>
                      <td>{q.question_type}</td>
                      <td style={{ color: '#9ca3af' }}>{new Date(q.created_at).toLocaleDateString()}</td>
                      <td>
                        <button 
                          className="btn btn-secondary"
                          style={{ padding: '0.4rem', color: '#ef4444', borderColor: 'rgba(239, 68, 68, 0.2)' }}
                          onClick={() => handleDeleteQuestion(q.id)}
                        >
                          <Trash size={14} />
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

        </div>
      )}
    </div>
  );
}
