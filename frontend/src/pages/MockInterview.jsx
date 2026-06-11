import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  Play, MessageSquare, Timer, ArrowRight, CheckCircle, 
  Award, ShieldAlert, BookOpen, RotateCcw, ArrowLeft 
} from 'lucide-react';
import Editor from '@monaco-editor/react';
import apiClient from '../config';

export default function MockInterview() {
  const navigate = useNavigate();
  const [step, setStep] = useState('setup'); // setup | active | result
  const [interviewType, setInterviewType] = useState('OnlineAssessment'); // OnlineAssessment | TechnicalCoding | HRBehavioral
  const [questions, setQuestions] = useState([]);
  const [answers, setAnswers] = useState({}); // {question_index: "answer text"}
  const [currentIndex, setCurrentIndex] = useState(0);
  
  // Timer States
  const [timeLeft, setTimeLeft] = useState(0); // in seconds
  const [timerActive, setTimerActive] = useState(false);

  // Result States
  const [evaluation, setEvaluation] = useState(null);
  const [submitting, setSubmitting] = useState(false);
  const [loadingQuestions, setLoadingQuestions] = useState(false);
  const [alertTriggered, setAlertTriggered] = useState(false);

  // Countdown timer logic
  useEffect(() => {
    let interval = null;
    if (timerActive && timeLeft > 0) {
      interval = setInterval(() => {
        setTimeLeft((prev) => prev - 1);
      }, 1000);
    } else if (timeLeft === 0 && timerActive) {
      setTimerActive(false);
      handleFinishInterview(); // Auto submit when time runs out!
    }
    return () => clearInterval(interval);
  }, [timerActive, timeLeft]);

  // Alert when exactly 10 minutes (600 seconds) remain
  useEffect(() => {
    if (timerActive && timeLeft === 600 && !alertTriggered) {
      setAlertTriggered(true);
      alert("⚠️ Warning: Only 10 minutes remaining to complete your mock interview! Please review your answers and prepare to submit.");
    }
  }, [timeLeft, timerActive, alertTriggered]);

  const handleStartInterview = async () => {
    setLoadingQuestions(true);
    try {
      const res = await apiClient.get(`/mock-interviews/?type=${interviewType}`);
      setQuestions(res.data.questions);
      setAnswers({});
      setCurrentIndex(0);
      setTimeLeft(res.data.duration_minutes * 60);
      setAlertTriggered(false);
      setStep('active');
      setTimerActive(true);
    } catch (err) {
      console.error(err);
      alert('Could not start mock interview. Check backend seeding.');
    } finally {
      setLoadingQuestions(false);
    }
  };

  const handleFinishInterview = async () => {
    setTimerActive(false);
    setSubmitting(true);
    setStep('result');
    
    // Package answers
    const answersPayload = questions.map((q, idx) => ({
      question_id: q.id,
      question: q.description,
      answer: answers[idx] !== undefined ? answers[idx] : (q.question_type === 'coding' ? (q.answer ? q.answer.split('\n# --- SOLUTION ---\n')[0] : '') : 'No answer provided.')
    }));

    try {
      const res = await apiClient.post('/mock-interviews/', {
        interview_type: interviewType,
        answers: answersPayload
      });
      setEvaluation(res.data);
    } catch (err) {
      console.error(err);
      alert('Failed to evaluate interview responses.');
    } finally {
      setSubmitting(false);
    }
  };

  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  };

  // 1. Setup Screen
  if (step === 'setup') {
    return (
      <div style={{ maxWidth: '680px', margin: '0 auto' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', marginBottom: '2.5rem' }}>
          <button 
            className="btn btn-secondary" 
            style={{ padding: '0.5rem', borderRadius: '50%' }}
            onClick={() => navigate('/')}
          >
            <ArrowLeft size={16} />
          </button>
          <div>
            <h1 style={{ fontSize: '2rem', fontFamily: 'Outfit', fontWeight: 700, margin: 0 }}>
              AI Mock Interview Simulator
            </h1>
            <p style={{ color: '#9ca3af', fontSize: '0.9rem', marginTop: '0.25rem' }}>
              Simulate actual hiring rounds. Answer timed questions, receive immediate scores, per-question critiques, and custom model answers.
            </p>
          </div>
        </div>

        <div className="glass-panel" style={{ padding: '2.5rem' }}>
          <h3 style={{ fontSize: '1.25rem', fontFamily: 'Outfit', marginBottom: '1.5rem', color: 'white' }}>
            Select Interview Track
          </h3>

          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem', marginBottom: '2rem' }}>
            <div 
              style={{
                display: 'flex', gap: '1rem', alignItems: 'center', padding: '1.25rem', borderRadius: '12px',
                border: `1px solid ${interviewType === 'OnlineAssessment' ? 'var(--color-primary)' : 'rgba(255,255,255,0.06)'}`,
                background: interviewType === 'OnlineAssessment' ? 'rgba(99, 102, 241, 0.05)' : 'rgba(255,255,255,0.01)',
                cursor: 'pointer'
              }}
              onClick={() => setInterviewType('OnlineAssessment')}
            >
              <BookOpen size={24} color="#6366f1" />
              <div>
                <h4 style={{ color: 'white', marginBottom: '0.25rem' }}>Round 1: Online Technical Assessment (HackerRank Style)</h4>
                <p style={{ color: '#9ca3af', fontSize: '0.85rem' }}>A timed challenge featuring 20 MCQs (25 mins)</p>
              </div>
            </div>

            <div 
              style={{
                display: 'flex', gap: '1rem', alignItems: 'center', padding: '1.25rem', borderRadius: '12px',
                border: `1px solid ${interviewType === 'TechnicalCoding' ? 'var(--color-primary)' : 'rgba(255,255,255,0.06)'}`,
                background: interviewType === 'TechnicalCoding' ? 'rgba(99, 102, 241, 0.05)' : 'rgba(255,255,255,0.01)',
                cursor: 'pointer'
              }}
              onClick={() => setInterviewType('TechnicalCoding')}
            >
              <ShieldAlert size={24} color="#10b981" />
              <div>
                <h4 style={{ color: 'white', marginBottom: '0.25rem' }}>Round 2: Technical Programming Interview (Google/Meta Style)</h4>
                <p style={{ color: '#9ca3af', fontSize: '0.85rem' }}>Solve algorithmic/coding problems using the full interactive IDE (3 problems, 30 mins)</p>
              </div>
            </div>

            <div 
              style={{
                display: 'flex', gap: '1rem', alignItems: 'center', padding: '1.25rem', borderRadius: '12px',
                border: `1px solid ${interviewType === 'HRBehavioral' ? 'var(--color-primary)' : 'rgba(255,255,255,0.06)'}`,
                background: interviewType === 'HRBehavioral' ? 'rgba(99, 102, 241, 0.05)' : 'rgba(255,255,255,0.01)',
                cursor: 'pointer'
              }}
              onClick={() => setInterviewType('HRBehavioral')}
            >
              <MessageSquare size={24} color="#a855f7" />
              <div>
                <h4 style={{ color: 'white', marginBottom: '0.25rem' }}>Round 3: Behavioral / HR Interview (Amazon Style)</h4>
                <p style={{ color: '#9ca3af', fontSize: '0.85rem' }}>Questions on leadership principles, self-introduction, and project work (3 questions, 15 mins)</p>
              </div>
            </div>
          </div>

          <button 
            className="btn btn-primary" 
            style={{ width: '100%', padding: '1rem' }}
            onClick={handleStartInterview}
            disabled={loadingQuestions}
          >
            {loadingQuestions ? 'Loading Questions...' : (
              <>
                <Play size={18} />
                Start Simulation
              </>
            )}
          </button>
        </div>
      </div>
    );
  }

  // 2. Active Screen
  if (step === 'active') {
    const activeQ = questions[currentIndex];
    
    // Map topic to language
    const getEditorLanguage = (topic) => {
      const t = (topic || '').toLowerCase();
      if (t === 'javascript' || t === 'react') return 'javascript';
      if (t === 'sql') return 'sql';
      if (t === 'html') return 'html';
      if (t === 'css') return 'css';
      return 'python'; // default
    };
    const editorLanguage = activeQ ? getEditorLanguage(activeQ.topic) : 'python';
    
    return (
      <div style={{ maxWidth: '800px', margin: '0 auto' }}>
        
        {/* Top bar with timer */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
          <div>
            <span style={{ color: '#9ca3af', fontSize: '0.9rem' }}>
              Mock round: <strong>{
                interviewType === 'OnlineAssessment' ? 'Round 1: Online Technical Assessment' :
                interviewType === 'TechnicalCoding' ? 'Round 2: Technical Coding Round' :
                interviewType === 'HRBehavioral' ? 'Round 3: HR / Behavioral Round' : interviewType
              }</strong>
            </span>
            <h2 style={{ fontSize: '1.25rem', color: 'white', marginTop: '0.25rem' }}>
              Question {currentIndex + 1} of {questions.length}
            </h2>
          </div>
          
          <div style={{
            display: 'flex', alignItems: 'center', gap: '0.5rem', 
            background: timeLeft <= 600 ? 'rgba(239, 68, 68, 0.2)' : 'rgba(239, 68, 68, 0.1)',
            border: timeLeft <= 600 ? '2px solid #ef4444' : '1px solid rgba(239, 68, 68, 0.25)', 
            color: '#ef4444', padding: '0.5rem 1rem', borderRadius: '10px',
            animation: timeLeft <= 600 ? 'pulse-danger 1.5s infinite alternate' : 'none'
          }}>
            <Timer size={18} />
            <span style={{ fontWeight: 'bold', fontFamily: 'monospace', fontSize: '1.1rem' }}>
              {timeLeft <= 600 ? '⚠️ ' : ''}{formatTime(timeLeft)}
            </span>
          </div>
        </div>

        {timeLeft <= 600 && (
          <div style={{
            backgroundColor: 'rgba(239, 68, 68, 0.15)',
            border: '1px solid rgba(239, 68, 68, 0.3)',
            borderRadius: '10px',
            padding: '0.75rem 1.25rem',
            color: '#f87171',
            fontSize: '0.9rem',
            fontWeight: 500,
            marginBottom: '1.5rem',
            display: 'flex',
            alignItems: 'center',
            gap: '0.5rem',
            animation: 'pulse-danger 1.5s infinite alternate'
          }}>
            <span>⚠️</span>
            <strong>Warning:</strong> Less than 10 minutes remaining! Please review and submit your answers.
          </div>
        )}

        {/* Question Panel */}
        <div className="glass-panel" style={{ padding: '2.5rem', marginBottom: '1.5rem' }}>
          {activeQ && (
            <>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                <h3 style={{ fontSize: '1.25rem', color: 'white', fontFamily: 'Outfit', margin: 0 }}>
                  {activeQ.title}
                </h3>
                <span className={`badge badge-${activeQ.difficulty.toLowerCase().replace(' ', '-')}`}>
                  {activeQ.difficulty}
                </span>
              </div>
              <p style={{ color: '#d1d5db', lineHeight: '1.6', marginBottom: '2rem', whiteSpace: 'pre-wrap' }}>
                {activeQ.description}
              </p>
              
              <div className="form-group">
                {activeQ.question_type === 'coding' ? (
                  <>
                    <label className="form-label" style={{ marginBottom: '0.75rem', display: 'block' }}>Code Editor ({activeQ.topic})</label>
                    <div style={{ height: '320px', border: '1px solid var(--border-glass)', borderRadius: '8px', overflow: 'hidden', background: '#1e1e1e' }}>
                      <Editor
                        height="100%"
                        language={editorLanguage}
                        theme="vs-dark"
                        value={answers[currentIndex] !== undefined ? answers[currentIndex] : (activeQ.answer ? activeQ.answer.split('\n# --- SOLUTION ---\n')[0] : '# Write code here\n')}
                        onChange={(val) => setAnswers({ ...answers, [currentIndex]: val })}
                        options={{
                          fontSize: 14,
                          minimap: { enabled: false },
                          automaticLayout: true,
                          padding: { top: 12 }
                        }}
                      />
                    </div>
                  </>
                ) : activeQ.question_type === 'multiple_choice' ? (
                  <>
                    <label className="form-label" style={{ marginBottom: '0.75rem', display: 'block' }}>Choose the Correct Option</label>
                    <div className="mcq-container">
                      {(activeQ.test_cases || []).map((option, idx) => {
                        const letter = String.fromCharCode(65 + idx);
                        const isSelected = answers[currentIndex] === option;
                        return (
                          <div
                            key={idx}
                            className={`mcq-option-card ${isSelected ? 'selected' : ''}`}
                            onClick={() => setAnswers({ ...answers, [currentIndex]: option })}
                          >
                            <div className="mcq-indicator">
                              {letter}
                            </div>
                            <div style={{ fontSize: '0.95rem', color: isSelected ? 'white' : '#d1d5db' }}>
                              {option}
                            </div>
                          </div>
                        );
                      })}
                    </div>
                  </>
                ) : (
                  <>
                    <label className="form-label">Type Your Response</label>
                    <textarea
                      className="form-input"
                      rows={8}
                      style={{ resize: 'vertical', background: '#05070c', color: '#d1d5db', border: '1px solid rgba(255,255,255,0.05)' }}
                      placeholder="Answer in detail. Focus on technical clarity, scenarios, or background experience..."
                      value={answers[currentIndex] || ''}
                      onChange={(e) => setAnswers({ ...answers, [currentIndex]: e.target.value })}
                    />
                  </>
                )}
              </div>
            </>
          )}
        </div>

        {/* Action Controls */}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <button
            className="btn btn-secondary"
            onClick={() => setCurrentIndex((prev) => Math.max(0, prev - 1))}
            disabled={currentIndex === 0}
          >
            Previous
          </button>

          <button
            className="btn btn-secondary"
            style={{ borderColor: 'rgba(239, 68, 68, 0.4)', color: '#ef4444' }}
            onClick={() => {
              if (window.confirm("Are you sure you want to cancel and exit this mock round?")) {
                setStep('setup');
                setTimerActive(false);
              }
            }}
          >
            Exit Round
          </button>

          {currentIndex < questions.length - 1 ? (
            <button
              className="btn btn-secondary"
              onClick={() => setCurrentIndex((prev) => prev + 1)}
            >
              Next Question
              <ArrowRight size={16} />
            </button>
          ) : (
            <button
              className="btn btn-accent"
              onClick={handleFinishInterview}
            >
              <CheckCircle size={16} />
              Submit Interview
            </button>
          )}
        </div>

      </div>
    );
  }

  // 3. Results Screen
  return (
    <div style={{ maxWidth: '800px', margin: '0 auto' }}>
      <div style={{ marginBottom: '2.5rem', textAlign: 'center' }}>
        <h1 style={{ fontSize: '2.25rem', fontFamily: 'Outfit', fontWeight: 700, marginBottom: '0.5rem' }}>
          Interview Summary Report
        </h1>
        <p style={{ color: '#9ca3af' }}>
          Evaluation results powered by interview intelligence.
        </p>
      </div>

      {submitting ? (
        <div className="glass-panel" style={{ padding: '4rem', textAlign: 'center', color: '#9ca3af' }}>
          <div style={{ display: 'inline-block', width: '40px', height: '40px', border: '3px solid rgba(255,255,255,0.1)', borderTopColor: '#6366f1', borderRadius: '50%', animation: 'spin 1s linear infinite', marginBottom: '1.5rem' }}></div>
          <p>AI is grading your answers and preparing feedback. Please wait...</p>
        </div>
      ) : evaluation ? (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
          
          {/* Summary Card */}
          <div className="glass-panel" style={{ padding: '2.5rem', display: 'flex', gap: '2rem', flexWrap: 'wrap', alignItems: 'center' }}>
            <div style={{
              width: '120px', height: '120px', borderRadius: '50%',
              background: 'linear-gradient(135deg, #6366f1, #a855f7)',
              display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center',
              boxShadow: '0 0 30px rgba(99, 102, 241, 0.4)'
            }}>
              <span style={{ fontSize: '2.5rem', fontWeight: 'bold', color: 'white', fontFamily: 'Outfit' }}>
                {evaluation.score}
              </span>
              <span style={{ fontSize: '0.75rem', color: 'rgba(255,255,255,0.7)', textTransform: 'uppercase' }}>
                Score
              </span>
            </div>

            <div style={{ flex: 1, minWidth: '280px' }}>
              <h3 style={{ fontSize: '1.5rem', fontFamily: 'Outfit', color: 'white', marginBottom: '0.5rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <Award color="#f59e0b" />
                Performance Evaluation
              </h3>
              <div style={{ display: 'flex', gap: '1.5rem', marginBottom: '0.75rem', fontSize: '0.95rem' }}>
                <span style={{ color: '#d1d5db' }}>
                  Passed: <strong style={{ color: 'white' }}>{evaluation.passed_count !== undefined ? evaluation.passed_count : (evaluation.questions || []).filter(q => (q.score !== undefined ? q.score : 70) >= 70).length} / {evaluation.total_questions !== undefined ? evaluation.total_questions : (evaluation.questions || []).length}</strong> Questions
                </span>
                <span style={{ color: '#d1d5db' }}>
                  Average Rating: <strong style={{ color: 'white' }}>{evaluation.score}%</strong>
                </span>
              </div>
              <p style={{ color: '#d1d5db', lineHeight: '1.6', fontSize: '0.95rem' }}>
                {evaluation.feedback}
              </p>
            </div>
          </div>

          {/* Question Breakdown List */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
            <h3 style={{ fontSize: '1.25rem', fontFamily: 'Outfit', color: 'white' }}>Question-by-Question Review</h3>
            
            {evaluation.questions.map((item, idx) => (
              <div key={idx} className="glass-panel" style={{ padding: '2rem' }}>
                <h4 style={{ color: 'white', fontSize: '1.1rem', marginBottom: '0.75rem', fontFamily: 'Outfit' }}>
                  Q{idx + 1}: {item.question}
                </h4>
                
                <div style={{ marginBottom: '1.25rem' }}>
                  <span className="form-label" style={{ fontSize: '0.75rem', color: '#a855f7' }}>Your Response</span>
                  <div style={{ background: '#05070c', padding: '1rem', borderRadius: '8px', border: '1px solid rgba(255, 255, 255, 0.03)', fontSize: '0.9rem', color: '#d1d5db', whiteSpace: 'pre-wrap' }}>
                    {item.answer}
                  </div>
                </div>

                <div style={{ marginBottom: '1.25rem' }}>
                  <span className="form-label" style={{ fontSize: '0.75rem', color: '#ef4444' }}>AI Feedback</span>
                  <p style={{ fontSize: '0.9rem', color: '#9ca3af', lineHeight: '1.5' }}>
                    {item.evaluation}
                  </p>
                </div>

                <div>
                  <span className="form-label" style={{ fontSize: '0.75rem', color: '#10b981' }}>Model Answer</span>
                  <div style={{ background: 'rgba(16, 185, 129, 0.03)', padding: '1rem', borderRadius: '8px', border: '1px solid rgba(16, 185, 129, 0.15)', fontSize: '0.9rem', color: '#d1d5db', whiteSpace: 'pre-wrap' }}>
                    {item.model_answer}
                  </div>
                </div>
              </div>
            ))}
          </div>

          <div style={{ textAlign: 'center', marginTop: '1rem', display: 'flex', justifyContent: 'center', gap: '1rem' }}>
            <button 
              className="btn btn-secondary" 
              onClick={() => navigate('/')}
            >
              Back to Dashboard
            </button>
            <button 
              className="btn btn-primary" 
              onClick={() => setStep('setup')}
              style={{ padding: '0.85rem 2rem' }}
            >
              <RotateCcw size={16} />
              Try Another Round
            </button>
          </div>

        </div>
      ) : (
        <div style={{ color: '#ef4444', textAlign: 'center' }}>Something went wrong.</div>
      )}
    </div>
  );
}
