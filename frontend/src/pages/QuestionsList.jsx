import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Search, Filter, Code, FileText, ChevronRight } from 'lucide-react';
import apiClient from '../config';

export default function QuestionsList() {
  const [questions, setQuestions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  
  // Filtering States
  const [selectedTopic, setSelectedTopic] = useState('All');
  const [selectedDifficulty, setSelectedDifficulty] = useState('All');
  const [searchQuery, setSearchQuery] = useState('');
  const [activeTab, setActiveTab] = useState('All'); // 'All', 'Coding', 'MCQ'

  const navigate = useNavigate();

  const topics = ['All', 'Python', 'Django', 'React', 'JavaScript', 'SQL', 'HTML', 'CSS', 'Data Structures', 'Algorithms', 'Aptitude', 'Reasoning', 'English'];
  const difficulties = ['All', 'Easy', 'Medium', 'Hard', 'Extreme Hard'];

  useEffect(() => {
    fetchQuestions();
  }, [selectedTopic, selectedDifficulty]);

  const fetchQuestions = async () => {
    setLoading(true);
    try {
      let url = '/questions/';
      const params = [];
      if (selectedTopic !== 'All') params.push(`topic=${selectedTopic}`);
      if (selectedDifficulty !== 'All') params.push(`difficulty=${selectedDifficulty}`);
      
      if (params.length > 0) {
        url += `?${params.join('&')}`;
      }

      const res = await apiClient.get(url);
      setQuestions(res.data);
    } catch (err) {
      console.error(err);
      setError('Could not retrieve interview questions.');
    } finally {
      setLoading(false);
    }
  };

  const filteredQuestions = questions.filter(q => {
    const matchesSearch = q.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
      q.description.toLowerCase().includes(searchQuery.toLowerCase());
    if (!matchesSearch) return false;

    if (activeTab === 'Coding') {
      return q.question_type === 'coding';
    } else if (activeTab === 'MCQ') {
      return q.question_type === 'multiple_choice';
    }
    return true;
  });

  return (
    <div>
      <div style={{ marginBottom: '2.5rem' }}>
        <h1 style={{ fontSize: '2.25rem', fontFamily: 'Outfit', fontWeight: 700, marginBottom: '0.5rem' }}>
          Interview Question Bank
        </h1>
        <p style={{ color: '#9ca3af' }}>
          Practice technical coding problems, conceptual Q&As, aptitude tests, and English syntax.
        </p>
      </div>

      {/* Filter Options */}
      <div className="glass-panel" style={{ padding: '1.5rem', marginBottom: '2rem', display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
        
        {/* Search Bar */}
        <div style={{ display: 'flex', gap: '1rem', alignItems: 'center' }}>
          <div style={{ position: 'relative', flex: 1 }}>
            <Search size={18} color="#9ca3af" style={{ position: 'absolute', left: '12px', top: '50%', transform: 'translateY(-50%)' }} />
            <input 
              type="text" 
              className="form-input" 
              style={{ paddingLeft: '2.5rem' }} 
              placeholder="Search by keyword, concept, or code statement..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
            />
          </div>
        </div>

        {/* Topic Filter Pills */}
        <div>
          <span className="form-label" style={{ marginBottom: '0.75rem', display: 'block' }}>Filter By Topic</span>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
            {topics.map((t, i) => (
              <button
                key={i}
                onClick={() => setSelectedTopic(t)}
                style={{
                  padding: '0.4rem 0.9rem', fontSize: '0.85rem', borderRadius: '8px', border: '1px solid rgba(255, 255, 255, 0.08)',
                  cursor: 'pointer', transition: 'var(--transition-smooth)',
                  background: selectedTopic === t ? 'var(--color-primary)' : 'rgba(255, 255, 255, 0.02)',
                  color: selectedTopic === t ? 'white' : 'var(--text-muted)'
                }}
              >
                {t}
              </button>
            ))}
          </div>
        </div>

        {/* Difficulty Filter Pills */}
        <div>
          <span className="form-label" style={{ marginBottom: '0.75rem', display: 'block' }}>Filter By Difficulty</span>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
            {difficulties.map((d, i) => (
              <button
                key={i}
                onClick={() => setSelectedDifficulty(d)}
                style={{
                  padding: '0.4rem 0.9rem', fontSize: '0.85rem', borderRadius: '8px', border: '1px solid rgba(255, 255, 255, 0.08)',
                  cursor: 'pointer', transition: 'var(--transition-smooth)',
                  background: selectedDifficulty === d ? 'var(--color-primary)' : 'rgba(255, 255, 255, 0.02)',
                  color: selectedDifficulty === d ? 'white' : 'var(--text-muted)'
                }}
              >
                {d}
              </button>
            ))}
          </div>
        </div>

      </div>

      {/* Tab Selectors */}
      <div style={{ display: 'flex', gap: '0.5rem', borderBottom: '1px solid var(--border-glass)', marginBottom: '1.5rem', paddingBottom: '0.25rem' }}>
        {[
          { label: 'All Questions', id: 'All' },
          { label: 'Coding Challenges', id: 'Coding' },
          { label: 'Multiple Choice (MCQs)', id: 'MCQ' }
        ].map((tab) => {
          const isActive = activeTab === tab.id;
          return (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              style={{
                background: 'none',
                border: 'none',
                borderBottom: isActive ? '2px solid var(--color-primary)' : '2px solid transparent',
                color: isActive ? 'white' : 'var(--text-muted)',
                padding: '0.75rem 1.25rem',
                fontSize: '0.95rem',
                fontWeight: 600,
                cursor: 'pointer',
                transition: 'var(--transition-smooth)',
                marginBottom: '-5px'
              }}
            >
              {tab.label}
            </button>
          );
        })}
      </div>

      {/* Questions List Table */}
      {loading ? (
        <div style={{ textAlign: 'center', padding: '3rem', color: '#9ca3af' }}>
          Searching matching questions...
        </div>
      ) : error ? (
        <div style={{ textAlign: 'center', color: '#ef4444', padding: '1rem' }}>{error}</div>
      ) : filteredQuestions.length === 0 ? (
        <div className="glass-panel" style={{ textAlign: 'center', padding: '4rem', color: '#9ca3af' }}>
          No questions match your filter query. Try selecting different options.
        </div>
      ) : (
        <div className="glass-panel" style={{ overflowX: 'auto' }}>
          <table className="premium-table">
            <thead>
              <tr>
                <th>Title</th>
                <th>Topic</th>
                <th>Difficulty</th>
                <th>Type</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {filteredQuestions.map((q) => (
                <tr key={q.id}>
                  <td style={{ fontWeight: 600 }}>{q.title}</td>
                  <td>
                    <span style={{ 
                      background: 'rgba(99, 102, 241, 0.1)', color: '#818cf8', 
                      padding: '0.25rem 0.6rem', borderRadius: '6px', fontSize: '0.8rem' 
                    }}>
                      {q.topic}
                    </span>
                  </td>
                  <td>
                    <span className={`badge badge-${q.difficulty.toLowerCase().replace(' ', '-')}`}>
                      {q.difficulty}
                    </span>
                  </td>
                  <td>
                    <span style={{ display: 'flex', alignItems: 'center', gap: '0.35rem', color: '#9ca3af', fontSize: '0.85rem' }}>
                      {q.question_type === 'coding' ? (
                        <>
                          <Code size={14} color="#6366f1" />
                          Coding
                        </>
                      ) : (
                        <>
                          <FileText size={14} color="#a855f7" />
                          {q.question_type === 'multiple_choice' ? 'Quiz / MCQ' : 'Text Answer'}
                        </>
                      )}
                    </span>
                  </td>
                  <td>
                    <button 
                      className="btn btn-secondary" 
                      style={{ padding: '0.4rem 0.85rem', fontSize: '0.8rem', borderRadius: '6px' }}
                      onClick={() => navigate(`/practice/${q.id}`)}
                    >
                      Solve Question
                      <ChevronRight size={14} style={{ marginLeft: '0.2rem' }} />
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
