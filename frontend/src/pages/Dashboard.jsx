import React, { useState, useEffect } from 'react';
import { Award, Target, BrainCircuit, RefreshCw, BarChart2, Star, Zap } from 'lucide-react';
import apiClient from '../config';

export default function Dashboard({ user }) {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const res = await apiClient.get('/analytics/');
      setStats(res.data.candidate_stats);
    } catch (err) {
      console.error(err);
      setError('Failed to fetch dashboard data. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const triggerAIRecommendation = async () => {
    setRefreshing(true);
    try {
      const res = await apiClient.post('/recommendations/');
      // Re-fetch analytics to get updated recommendations and values
      await fetchDashboardData();
    } catch (err) {
      console.error(err);
      alert('Could not update AI plan. Please check backend connection.');
    } finally {
      setRefreshing(false);
    }
  };

  if (loading) {
    return (
      <div style={{ padding: '2rem', textAlign: 'center', color: '#9ca3af' }}>
        Retrieving performance statistics...
      </div>
    );
  }

  if (error) {
    return (
      <div className="glass-panel" style={{ padding: '2rem', textAlign: 'center', color: '#ef4444' }}>
        {error}
      </div>
    );
  }

  // Find max daily count for SVG chart scaling
  const maxDailyCount = Math.max(...(stats.daily_activity || []).map(d => d.count), 1);

  return (
    <div>
      <div style={{ marginBottom: '2.5rem' }}>
        <h1 style={{ fontSize: '2.25rem', fontFamily: 'Outfit', fontWeight: 700, marginBottom: '0.5rem' }}>
          Welcome back, {user.name}!
        </h1>
        <p style={{ color: '#9ca3af' }}>
          Here is your technical interview preparation progress and personalized study plan.
        </p>
      </div>

      {/* Main KPI Stats Row */}
      <div className="dashboard-grid">
        <div className="glass-panel dashboard-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
            <span className="card-title">Solved Questions</span>
            <Award size={20} color="#6366f1" />
          </div>
          <div className="card-value">{stats.solved_count}</div>
          <p style={{ color: '#9ca3af', fontSize: '0.8rem', marginTop: '0.5rem' }}>
            Across all topics & levels
          </p>
        </div>

        <div className="glass-panel dashboard-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
            <span className="card-title">Accuracy Rate</span>
            <Target size={20} color="#10b981" />
          </div>
          <div className="card-value">{stats.accuracy}%</div>
          <p style={{ color: '#9ca3af', fontSize: '0.8rem', marginTop: '0.5rem' }}>
            Passed vs Total submissions
          </p>
        </div>

        <div className="glass-panel dashboard-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
            <span className="card-title">Coding Score</span>
            <Zap size={20} color="#a855f7" />
          </div>
          <div className="card-value">{stats.coding_score}%</div>
          <p style={{ color: '#9ca3af', fontSize: '0.8rem', marginTop: '0.5rem' }}>
            Average test case accuracy
          </p>
        </div>

        <div className="glass-panel dashboard-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
            <span className="card-title">Daily Streak</span>
            <RefreshCw size={20} color="#f59e0b" />
          </div>
          <div className="card-value" style={{ color: '#f59e0b', textShadow: '0 0 10px rgba(245, 158, 11, 0.2)' }}>
            🔥 {stats.streak} Days
          </div>
          <p style={{ color: '#9ca3af', fontSize: '0.8rem', marginTop: '0.5rem' }}>
            Consecutive active days
          </p>
        </div>
      </div>

      {/* Split section: AI Plan & Strengths */}
      <div style={{ display: 'flex', gap: '2rem', flexWrap: 'wrap', marginBottom: '2rem' }}>
        
        {/* AI study plan block */}
        <div className="glass-panel" style={{ flex: '1.5', minWidth: '350px', padding: '2rem' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
              <BrainCircuit size={24} color="#a855f7" />
              <h2 style={{ fontSize: '1.25rem', fontFamily: 'Outfit' }}>AI Study Recommendation</h2>
            </div>
            <button 
              className="btn btn-secondary" 
              style={{ padding: '0.5rem 1rem', fontSize: '0.85rem' }} 
              onClick={triggerAIRecommendation}
              disabled={refreshing}
            >
              <RefreshCw size={14} className={refreshing ? 'spin-animation' : ''} />
              {refreshing ? 'Analyzing...' : 'Re-Analyze'}
            </button>
          </div>

          <div 
            style={{ 
              color: '#d1d5db', lineHeight: '1.6', fontSize: '0.95rem',
              backgroundColor: 'rgba(255, 255, 255, 0.02)', padding: '1.25rem',
              borderRadius: '12px', border: '1px solid rgba(255, 255, 255, 0.05)',
              maxHeight: '320px', overflowY: 'auto'
            }}
          >
            {/* Simple Markdown Render simulation */}
            {stats.recommendation.split('\n').map((line, idx) => {
              if (line.startsWith('###')) {
                return <h4 key={idx} style={{ color: 'white', marginTop: '1.25rem', marginBottom: '0.5rem', fontFamily: 'Outfit' }}>{line.replace('###', '').trim()}</h4>;
              } else if (line.startsWith('-')) {
                return <li key={idx} style={{ marginLeft: '1rem', marginBottom: '0.35rem' }}>{line.replace('-', '').trim()}</li>;
              }
              return <p key={idx} style={{ marginBottom: '0.5rem' }}>{line}</p>;
            })}
          </div>
        </div>

        {/* Strengths / Weaknesses */}
        <div className="glass-panel" style={{ flex: '1', minWidth: '280px', padding: '2rem', display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
          <div>
            <h3 style={{ fontSize: '1.1rem', fontFamily: 'Outfit', marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem', color: '#10b981' }}>
              <Star size={18} />
              Platform Strengths
            </h3>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
              {stats.strengths.map((s, i) => (
                <span key={i} className="badge badge-easy" style={{ fontSize: '0.8rem', padding: '0.4rem 0.8rem' }}>
                  {s}
                </span>
              ))}
            </div>
          </div>

          <div style={{ borderTop: '1px solid var(--border-glass)', paddingTop: '1.5rem' }}>
            <h3 style={{ fontSize: '1.1rem', fontFamily: 'Outfit', marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem', color: '#ef4444' }}>
              <BarChart2 size={18} />
              Growth Areas (Weak Topics)
            </h3>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
              {stats.weaknesses.map((w, i) => (
                <span key={i} className="badge badge-hard" style={{ fontSize: '0.8rem', padding: '0.4rem 0.8rem' }}>
                  {w}
                </span>
              ))}
            </div>
          </div>
        </div>

      </div>

      {/* Grid: Charts (Topic performance, Weekly activity) */}
      <div style={{ display: 'flex', gap: '2rem', flexWrap: 'wrap' }}>
        
        {/* Topic performance list */}
        <div className="glass-panel" style={{ flex: '1.2', minWidth: '350px', padding: '2rem' }}>
          <h3 style={{ fontSize: '1.2rem', fontFamily: 'Outfit', marginBottom: '1.5rem' }}>Topic-wise Performance</h3>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            {stats.topic_performance.map((tp, idx) => (
              <div key={idx}>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem', marginBottom: '0.25rem' }}>
                  <span style={{ fontWeight: 500 }}>{tp.topic}</span>
                  <span style={{ color: '#9ca3af' }}>{tp.solved_questions} Solved ({tp.percentage}%)</span>
                </div>
                <div style={{ height: '8px', background: 'rgba(255, 255, 255, 0.05)', borderRadius: '4px', overflow: 'hidden' }}>
                  <div style={{ 
                    height: '100%', 
                    width: `${tp.percentage}%`, 
                    background: 'linear-gradient(90deg, #6366f1, #a855f7)',
                    borderRadius: '4px',
                    transition: 'width 1s ease-in-out'
                  }}></div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Daily Activity Chart */}
        <div className="glass-panel" style={{ flex: '1', minWidth: '280px', padding: '2rem', display: 'flex', flexDirection: 'column' }}>
          <h3 style={{ fontSize: '1.2rem', fontFamily: 'Outfit', marginBottom: '1.5rem' }}>Daily Solving Activity</h3>
          
          {/* Simple Custom SVG Bar Chart */}
          <div style={{ display: 'flex', height: '180px', alignItems: 'flex-end', justifyContent: 'space-around', paddingBottom: '1rem', borderBottom: '1px solid rgba(255, 255, 255, 0.1)' }}>
            {stats.daily_activity.map((da, idx) => {
              const barHeight = (da.count / maxDailyCount) * 100;
              return (
                <div key={idx} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', flex: 1, gap: '0.5rem' }}>
                  <span style={{ fontSize: '0.75rem', color: '#9ca3af' }}>{da.count}</span>
                  <div style={{
                    width: '20px',
                    height: `${Math.max(barHeight, 5)}%`,
                    background: da.count > 0 ? 'linear-gradient(180deg, #6366f1, #818cf8)' : 'rgba(255, 255, 255, 0.02)',
                    borderRadius: '4px 4px 0 0',
                    transition: 'height 0.5s ease-out'
                  }}></div>
                  <span style={{ fontSize: '0.75rem', color: '#9ca3af', marginTop: '0.25rem' }}>{da.date}</span>
                </div>
              );
            })}
          </div>
          
          <div style={{ marginTop: 'auto', paddingTop: '1rem', display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem' }}>
            <span style={{ color: '#9ca3af' }}>Difficulty solved:</span>
            <div style={{ display: 'flex', gap: '0.75rem' }}>
              {stats.difficulty_analysis.map((da, idx) => (
                <span key={idx} style={{ fontWeight: 600 }}>
                  <span style={{ 
                    color: da.difficulty === 'Easy' ? '#10b981' : 
                           da.difficulty === 'Medium' ? '#f59e0b' : 
                           da.difficulty === 'Hard' ? '#ef4444' : '#a855f7' 
                  }}>
                    {da.difficulty === 'Extreme Hard' ? 'EX' : da.difficulty.charAt(0)}
                  </span>
                  : {da.solved}
                </span>
              ))}
            </div>
          </div>
        </div>

      </div>
    </div>
  );
}
