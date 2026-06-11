import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import Editor from '@monaco-editor/react';
import { 
  Play, CheckCircle, AlertTriangle, Terminal, 
  History, HelpCircle, ArrowLeft, RefreshCw,
  ArrowRight, Award
} from 'lucide-react';
import apiClient from '../config';

export default function CodingPractice() {
  const { id } = useParams();
  const navigate = useNavigate();

  const [question, setQuestion] = useState(null);
  const [relatedQuestions, setRelatedQuestions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  
  // Editor / Input settings
  const [language, setLanguage] = useState('python');
  const [code, setCode] = useState('');
  const [textAnswer, setTextAnswer] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [pastSubmissions, setPastSubmissions] = useState([]);
  const [modelSolution, setModelSolution] = useState('');
  const [showSolution, setShowSolution] = useState(false);
  
  // Output Console
  const [consoleOutput, setConsoleOutput] = useState('');
  const [consoleStatus, setConsoleStatus] = useState(''); // success, error, loading
  const [consoleTime, setConsoleTime] = useState(0.0);

  // Quiz states for MCQ Topic Assessment mode
  const [quizAnswers, setQuizAnswers] = useState({}); // { [qId]: option }
  const [quizSubmitted, setQuizSubmitted] = useState(false);
  const [quizSubmitting, setQuizSubmitting] = useState(false);
  const [quizResults, setQuizResults] = useState([]); // [ { question: q, isCorrect: bool, userAnswer: str, correctOption: str } ]

  useEffect(() => {
    fetchQuestionDetails();
    fetchSubmissionHistory();
  }, [id]);

  // Reset quiz states when topic changes
  useEffect(() => {
    if (question) {
      setQuizAnswers({});
      setQuizSubmitted(false);
      setQuizResults([]);
    }
  }, [question?.topic]);

  const fetchQuestionDetails = async () => {
    try {
      const res = await apiClient.get(`/questions/${id}/`);
      setQuestion(res.data);
      fetchRelatedQuestions(res.data.topic);
      
      // Load template code if coding
      if (res.data.question_type === 'coding') {
        const parts = (res.data.answer || '').split('\n# --- SOLUTION ---\n');
        const starter = parts[0] || '';
        const solution = parts[1] || '';
        setCode(starter);
        setModelSolution(solution);

        // Auto-select language based on topic
        const topic = (res.data.topic || '').toLowerCase();
        let lang = 'python';
        if (topic === 'javascript' || topic === 'react') {
          lang = 'javascript';
        } else if (topic === 'sql') {
          lang = 'sql';
        } else if (topic === 'html') {
          lang = 'html';
        } else if (topic === 'css') {
          lang = 'css';
        }
        setLanguage(lang);
      } else {
        setModelSolution(res.data.answer || '');
      }
    } catch (err) {
      console.error(err);
      setError('Failed to load question details.');
    } finally {
      setLoading(false);
    }
  };

  const fetchRelatedQuestions = async (topic) => {
    try {
      const res = await apiClient.get(`/questions/?topic=${topic}`);
      const sorted = res.data.sort((a, b) => a.id - b.id);
      setRelatedQuestions(sorted);
    } catch (err) {
      console.error("Error fetching related questions", err);
    }
  };

  const fetchSubmissionHistory = async () => {
    try {
      const res = await apiClient.get('/submissions/');
      // Filter submissions for this specific question
      const filtered = res.data.filter(s => s.question === parseInt(id));
      setPastSubmissions(filtered);
    } catch (err) {
      console.error('Error fetching submissions', err);
    }
  };

  const handleLanguageChange = (lang) => {
    setLanguage(lang);
    // Adjust default code stubs for Java/C++ if selected
    if (lang === 'java') {
      setCode(`public class Main {\n    public static void main(String[] args) {\n        // Write Java code here\n    }\n}`);
    } else if (lang === 'cpp') {
      setCode(`#include <iostream>\nusing namespace std;\n\nint main() {\n    // Write C++ code here\n    return 0;\n}`);
    } else if (lang === 'javascript') {
      setCode(`// Write JavaScript code here\nconsole.log("Hello, World!");`);
    } else {
      const parts = (question.answer || '').split('\n# --- SOLUTION ---\n');
      setCode(parts[0] || '# Write python code here\n');
    }
  };

  const handleRunOrSubmit = async (isSubmitMode = false) => {
    setSubmitting(true);
    setConsoleStatus('loading');
    setConsoleOutput('Executing and verifying test cases...');
    
    try {
      const payload = {
        question: question.id,
        code: question.question_type === 'coding' ? code : textAnswer,
        language: question.question_type === 'coding' ? language : 'text'
      };

      const res = await apiClient.post('/submissions/', payload);
      
      setConsoleTime(res.data.execution_time);
      
      if (res.data.status === 'passed') {
        setConsoleStatus('success');
        let out = `SUCCESS: Answer evaluated!\n\nScore: ${res.data.score}%\nExecution Time: ${res.data.execution_time}s\n\nRuntime Output:\n${res.data.output}`;
        setConsoleOutput(out);
      } else if (res.data.status === 'failed') {
        setConsoleStatus('failed');
        let out = `FAILED: Correctness check did not match expected output.\n\nScore: ${res.data.score}%\n\n${res.data.output}`;
        setConsoleOutput(out);
      } else {
        setConsoleStatus('error');
        setConsoleOutput(`ERROR: ${res.data.status.toUpperCase()}\n\n${res.data.output}`);
      }

      // Refresh submissions list
      fetchSubmissionHistory();
    } catch (err) {
      console.error(err);
      setConsoleStatus('error');
      setConsoleOutput(err.response?.data?.error_message || 'Compilation or connection error. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  const handleQuizSubmit = async () => {
    setQuizSubmitting(true);
    try {
      // 1. Submit all answers to database (to update user analytics/progress)
      const submitPromises = relatedQuestions.map(q => {
        const userAnswer = quizAnswers[q.id] || '';
        return apiClient.post('/submissions/', {
          question: q.id,
          code: userAnswer,
          language: 'text'
        });
      });
      
      await Promise.all(submitPromises);
      
      // 2. Evaluate results in frontend for immediate detailed report
      const results = relatedQuestions.map(q => {
        const userAnswer = quizAnswers[q.id] || '';
        const correctOption = q.answer || '';
        const isCorrect = userAnswer.trim().toLowerCase() === correctOption.trim().toLowerCase();
        return {
          question: q,
          userAnswer,
          correctOption,
          isCorrect
        };
      });
      
      setQuizResults(results);
      setQuizSubmitted(true);
    } catch (err) {
      console.error("Error submitting quiz", err);
      alert("Failed to submit assessment responses. Please try again.");
    } finally {
      setQuizSubmitting(false);
    }
  };

  if (loading) return <div style={{ color: '#9ca3af', padding: '2rem' }}>Loading workspace...</div>;
  if (error) return <div className="glass-panel" style={{ color: '#ef4444', padding: '2rem' }}>{error}</div>;

  const currentIdx = relatedQuestions.findIndex(q => q.id === parseInt(id));
  const prevDisabled = currentIdx <= 0;
  const nextDisabled = currentIdx === -1 || currentIdx >= relatedQuestions.length - 1;

  const handlePrevQuestion = () => {
    if (!prevDisabled) {
      navigate(`/practice/${relatedQuestions[currentIdx - 1].id}`);
    }
  };

  const handleNextQuestion = () => {
    if (!nextDisabled) {
      navigate(`/practice/${relatedQuestions[currentIdx + 1].id}`);
    }
  };

  if (question.question_type !== 'coding' && quizSubmitted) {
    const correctCount = quizResults.filter(r => r.isCorrect).length;
    const totalCount = quizResults.length;
    const scorePercentage = Math.round((correctCount / totalCount) * 100);
    
    return (
      <div style={{ maxWidth: '800px', margin: '0 auto' }}>
        <div style={{ marginBottom: '2.5rem', textAlign: 'center' }}>
          <h1 style={{ fontSize: '2.25rem', fontFamily: 'Outfit', fontWeight: 700, marginBottom: '0.5rem' }}>
            {question.topic} Topic Test Results
          </h1>
          <p style={{ color: '#9ca3af' }}>
            Assessment feedback on {question.topic} concepts.
          </p>
        </div>

        {/* Score Card */}
        <div className="glass-panel" style={{ padding: '2.5rem', display: 'flex', gap: '2rem', flexWrap: 'wrap', alignItems: 'center', marginBottom: '2rem' }}>
          <div style={{
            width: '120px', height: '120px', borderRadius: '50%',
            background: 'linear-gradient(135deg, #6366f1, #a855f7)',
            display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center',
            boxShadow: '0 0 30px rgba(99, 102, 241, 0.4)'
          }}>
            <span style={{ fontSize: '2rem', fontWeight: 'bold', color: 'white', fontFamily: 'Outfit' }}>
              {scorePercentage}%
            </span>
            <span style={{ fontSize: '0.7rem', color: 'rgba(255,255,255,0.7)', textTransform: 'uppercase' }}>
              Score
            </span>
          </div>

          <div style={{ flex: 1, minWidth: '280px' }}>
            <h3 style={{ fontSize: '1.5rem', fontFamily: 'Outfit', color: 'white', marginBottom: '0.5rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <Award color="#f59e0b" />
              Practice Round Finished
            </h3>
            <div style={{ display: 'flex', gap: '1.5rem', marginBottom: '0.75rem', fontSize: '0.95rem' }}>
              <span style={{ color: '#d1d5db' }}>
                Correct Answers: <strong style={{ color: '#10b981' }}>{correctCount} / {totalCount}</strong>
              </span>
              <span style={{ color: '#d1d5db' }}>
                Incorrect: <strong style={{ color: '#ef4444' }}>{totalCount - correctCount}</strong>
              </span>
            </div>
            <p style={{ color: '#d1d5db', lineHeight: '1.6', fontSize: '0.95rem' }}>
              {scorePercentage >= 80 
                ? "Excellent job! You have demonstrated strong mastery of this topic." 
                : scorePercentage >= 50 
                ? "Good effort. Review the incorrect answers below to improve your understanding." 
                : "More practice needed. We recommend reviewing the study materials and retaking the test."}
            </p>
          </div>
        </div>

        {/* Detailed Breakdown */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem', marginBottom: '2rem' }}>
          <h3 style={{ fontSize: '1.25rem', fontFamily: 'Outfit', color: 'white' }}>Question Review</h3>
          
          {quizResults.map((item, idx) => (
            <div key={idx} className="glass-panel" style={{ padding: '2rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: '1rem', marginBottom: '0.75rem' }}>
                <h4 style={{ color: 'white', fontSize: '1.1rem', fontFamily: 'Outfit', margin: 0 }}>
                  Q{idx + 1}: {item.question.title}
                </h4>
                <span className={`badge badge-${item.isCorrect ? 'easy' : 'hard'}`}>
                  {item.isCorrect ? 'Correct' : 'Incorrect'}
                </span>
              </div>
              
              <p style={{ color: '#d1d5db', lineHeight: '1.6', marginBottom: '1.5rem', fontSize: '0.95rem' }}>
                {item.question.description}
              </p>
              
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontSize: '0.9rem' }}>
                  <span style={{ color: '#9ca3af', minWidth: '120px' }}>Your Answer:</span>
                  <span style={{ 
                    color: item.isCorrect ? '#10b981' : '#ef4444', 
                    fontWeight: 600,
                    background: item.isCorrect ? 'rgba(16,185,129,0.06)' : 'rgba(239,68,68,0.06)',
                    padding: '0.25rem 0.5rem',
                    borderRadius: '4px'
                  }}>
                    {item.userAnswer || 'No answer provided'}
                  </span>
                </div>

                {!item.isCorrect && (
                  <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontSize: '0.9rem' }}>
                    <span style={{ color: '#9ca3af', minWidth: '120px' }}>Correct Answer:</span>
                    <span style={{ color: '#10b981', fontWeight: 600, background: 'rgba(16,185,129,0.06)', padding: '0.25rem 0.5rem', borderRadius: '4px' }}>
                      {item.correctOption}
                    </span>
                  </div>
                )}

                {item.question.answer && (
                  <div style={{ marginTop: '0.5rem', borderTop: '1px solid rgba(255,255,255,0.03)', paddingTop: '0.5rem' }}>
                    <span style={{ fontSize: '0.75rem', color: '#a855f7', display: 'block', marginBottom: '0.25rem' }}>Explanation / Reference Answer</span>
                    <p style={{ fontSize: '0.85rem', color: '#9ca3af', margin: 0, whiteSpace: 'pre-wrap' }}>
                      {item.question.answer}
                    </p>
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>

        {/* Actions */}
        <div style={{ display: 'flex', justifyContent: 'center', gap: '1rem' }}>
          <button 
            className="btn btn-secondary" 
            onClick={() => navigate('/questions')}
          >
            Back to Question Bank
          </button>
          <button 
            className="btn btn-primary" 
            onClick={() => {
              setQuizAnswers({});
              setQuizSubmitted(false);
              setQuizResults([]);
              navigate(`/practice/${relatedQuestions[0].id}`);
            }}
          >
            Retake Assessment
          </button>
        </div>
      </div>
    );
  }

  if (question.question_type !== 'coding') {
    return (
      <div style={{ maxWidth: '800px', margin: '0 auto' }}>
        {/* Header Bar */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', marginBottom: '2rem', flexWrap: 'wrap' }}>
          <button 
            className="btn btn-secondary" 
            style={{ padding: '0.5rem', borderRadius: '50%' }}
            onClick={() => navigate('/questions')}
          >
            <ArrowLeft size={16} />
          </button>
          <div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <span className={`badge badge-${question.difficulty.toLowerCase().replace(' ', '-')}`}>
                {question.difficulty}
              </span>
              <span style={{ background: 'rgba(255, 255, 255, 0.05)', padding: '0.2rem 0.6rem', borderRadius: '6px', fontSize: '0.75rem' }}>
                Topic: <strong>{question.topic}</strong>
              </span>
            </div>
            <h2 style={{ fontSize: '1.5rem', fontFamily: 'Outfit', color: 'white', marginTop: '0.25rem' }}>{question.title}</h2>
          </div>

          {/* Navigation Controls */}
          <div style={{ marginLeft: 'auto', display: 'flex', gap: '0.5rem' }}>
            <button 
              className="btn btn-secondary" 
              style={{ padding: '0.5rem 1rem', fontSize: '0.85rem' }}
              onClick={handlePrevQuestion}
              disabled={prevDisabled}
            >
              Previous
            </button>
            {nextDisabled ? (
              <button 
                className="btn btn-accent" 
                style={{ padding: '0.5rem 1.5rem', fontSize: '0.85rem', fontWeight: 600 }}
                onClick={handleQuizSubmit}
                disabled={quizSubmitting}
              >
                {quizSubmitting ? 'Submitting...' : 'Submit Quiz'}
              </button>
            ) : (
              <button 
                className="btn btn-secondary" 
                style={{ padding: '0.5rem 1rem', fontSize: '0.85rem' }}
                onClick={handleNextQuestion}
              >
                Next
              </button>
            )}
          </div>
        </div>

        {/* Centered Question Panel (same layout styling as Mock Interview Round 1) */}
        <div className="glass-panel" style={{ padding: '2.5rem', marginBottom: '1.5rem' }}>
          <h3 style={{ fontSize: '1.25rem', color: 'white', fontFamily: 'Outfit', marginBottom: '1rem', borderBottom: '1px solid rgba(255, 255, 255, 0.05)', paddingBottom: '0.5rem' }}>
            Problem Statement
          </h3>
          <div style={{ color: '#d1d5db', lineHeight: '1.6', fontSize: '0.95rem', whiteSpace: 'pre-wrap', marginBottom: '2.5rem' }}>
            {question.description}
          </div>

          {/* If multiple choice question */}
          {question.question_type === 'multiple_choice' && (
            <div>
              <label className="form-label" style={{ marginBottom: '0.75rem', display: 'block', fontSize: '1rem' }}>
                Choose the Correct Option
              </label>
              <div className="mcq-container">
                {(question.test_cases || []).map((option, idx) => {
                  const label = String.fromCharCode(65 + idx); // A, B, C, D...
                  const isSelected = quizAnswers[question.id] === option;
                  return (
                    <div
                      key={idx}
                      className={`mcq-option-card ${isSelected ? 'selected' : ''}`}
                      onClick={() => {
                        setQuizAnswers({
                          ...quizAnswers,
                          [question.id]: option
                        });
                      }}
                    >
                      <div className="mcq-indicator">
                        {label}
                      </div>
                      <div style={{ fontSize: '0.95rem', color: isSelected ? 'white' : '#d1d5db' }}>
                        {option}
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          )}

          {/* If plain text answer */}
          {question.question_type === 'text' && (
            <div>
              <label className="form-label" style={{ marginBottom: '0.75rem', display: 'block', fontSize: '1rem' }}>
                Your Answer
              </label>
              <textarea 
                className="form-input" 
                rows={6}
                style={{ resize: 'vertical', background: '#05070c', color: '#d1d5db', border: '1px solid rgba(255, 255, 255, 0.05)' }}
                placeholder="Type your response here..."
                value={quizAnswers[question.id] || ''}
                onChange={(e) => {
                  setQuizAnswers({
                    ...quizAnswers,
                    [question.id]: e.target.value
                  });
                }}
              />
            </div>
          )}

          {/* Navigation and submission buttons inside the card */}
          <div style={{ marginTop: '2.5rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderTop: '1px solid rgba(255, 255, 255, 0.05)', paddingTop: '1.5rem' }}>
            <button
              className="btn btn-secondary"
              onClick={handlePrevQuestion}
              disabled={prevDisabled}
            >
              Previous Question
            </button>
            {nextDisabled ? (
              <button
                className="btn btn-accent"
                style={{ padding: '0.85rem 2.5rem', fontWeight: 600 }}
                onClick={handleQuizSubmit}
                disabled={quizSubmitting}
              >
                {quizSubmitting ? 'Submitting...' : 'Submit Assessment'}
              </button>
            ) : (
              <button
                className="btn btn-primary"
                onClick={handleNextQuestion}
              >
                Next Question
                <ArrowRight size={16} style={{ marginLeft: '0.25rem' }} />
              </button>
            )}
          </div>
        </div>
      </div>
    );
  }

  return (
    <div>
      {/* Header Bar */}
      <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', marginBottom: '2rem', flexWrap: 'wrap' }}>
        <button 
          className="btn btn-secondary" 
          style={{ padding: '0.5rem', borderRadius: '50%' }}
          onClick={() => navigate('/questions')}
        >
          <ArrowLeft size={16} />
        </button>
        <div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <span className={`badge badge-${question.difficulty.toLowerCase().replace(' ', '-')}`}>
              {question.difficulty}
            </span>
            <span style={{ background: 'rgba(255, 255, 255, 0.05)', padding: '0.2rem 0.6rem', borderRadius: '6px', fontSize: '0.75rem' }}>
              Topic: <strong>{question.topic}</strong>
            </span>
          </div>
          <h2 style={{ fontSize: '1.5rem', fontFamily: 'Outfit', color: 'white', marginTop: '0.25rem' }}>{question.title}</h2>
        </div>

        {/* Navigation Controls */}
        <div style={{ marginLeft: 'auto', display: 'flex', gap: '0.5rem' }}>
          <button 
            className="btn btn-secondary" 
            style={{ padding: '0.5rem 1rem', fontSize: '0.85rem' }}
            onClick={handlePrevQuestion}
            disabled={prevDisabled}
          >
            Previous
          </button>
          <button 
            className="btn btn-secondary" 
            style={{ padding: '0.5rem 1rem', fontSize: '0.85rem' }}
            onClick={handleNextQuestion}
            disabled={nextDisabled}
          >
            Next
          </button>
        </div>
      </div>

      <div className="split-container">
        
        {/* Left Side: Question Prompt & Past attempts */}
        <div className="glass-panel left-panel">
          <div style={{ flex: 1, marginBottom: '2rem' }}>
            <h3 style={{ fontSize: '1.1rem', fontFamily: 'Outfit', color: 'white', marginBottom: '1rem', borderBottom: '1px solid rgba(255, 255, 255, 0.05)', paddingBottom: '0.5rem' }}>
              Problem Statement
            </h3>
            <div style={{ color: '#d1d5db', lineHeight: '1.6', fontSize: '0.95rem', whiteSpace: 'pre-wrap', marginBottom: '2rem' }}>
              {question.description}
            </div>

            {/* Reveal Solution Button */}
            <div style={{ marginBottom: '2.5rem', borderBottom: '1px solid rgba(255, 255, 255, 0.05)', paddingBottom: '1.5rem' }}>
              <button
                className="btn btn-secondary"
                style={{ width: '100%', fontSize: '0.85rem', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '0.5rem' }}
                onClick={() => setShowSolution(!showSolution)}
              >
                <HelpCircle size={14} />
                {showSolution ? 'Hide Model Answer' : 'Reveal Model Answer'}
              </button>
              {showSolution && (
                <div style={{
                  marginTop: '1rem',
                  background: 'rgba(255, 255, 255, 0.02)',
                  border: '1px solid rgba(255, 255, 255, 0.08)',
                  borderRadius: '8px',
                  padding: '1rem',
                  fontFamily: 'monospace',
                  fontSize: '0.9rem',
                  color: '#c084fc',
                  whiteSpace: 'pre-wrap',
                  maxHeight: '300px',
                  overflowY: 'auto'
                }}>
                  {modelSolution || question.answer}
                </div>
              )}
            </div>

            {/* If multiple choice question, show option selector cards */}
            {question.question_type === 'multiple_choice' && (
              <div style={{ marginTop: '2rem' }}>
                <h3 style={{ fontSize: '1.1rem', fontFamily: 'Outfit', color: 'white', marginBottom: '0.75rem' }}>
                  Select the Correct Option
                </h3>
                <div className="mcq-container">
                  {(question.test_cases || []).map((option, idx) => {
                    const label = String.fromCharCode(65 + idx); // A, B, C, D...
                    const isSelected = textAnswer === option;
                    return (
                      <div
                        key={idx}
                        className={`mcq-option-card ${isSelected ? 'selected' : ''}`}
                        onClick={() => { setTextAnswer(option); setConsoleOutput(''); }}
                      >
                        <div className="mcq-indicator">
                          {label}
                        </div>
                        <div style={{ fontSize: '0.95rem', color: isSelected ? 'white' : '#d1d5db' }}>
                          {option}
                        </div>
                      </div>
                    );
                  })}
                </div>
                
                <div style={{ marginTop: '1.5rem', display: 'flex', gap: '1rem' }}>
                  <button 
                    className="btn btn-primary"
                    onClick={() => handleRunOrSubmit(true)}
                    disabled={submitting || !textAnswer}
                  >
                    Submit Answer
                  </button>
                </div>

                {consoleOutput && (
                  <div style={{ 
                    marginTop: '1.5rem',
                    backgroundColor: consoleStatus === 'success' ? 'rgba(16, 185, 129, 0.1)' : 'rgba(239, 68, 68, 0.1)',
                    border: `1px solid ${consoleStatus === 'success' ? 'var(--color-success)' : 'var(--color-danger)'}`,
                    borderRadius: '8px',
                    padding: '1rem',
                    color: consoleStatus === 'success' ? '#10b981' : '#f87171',
                    fontSize: '0.95rem'
                  }}>
                    {consoleOutput}
                  </div>
                )}
              </div>
            )}

            {/* If plain text answer, show text input instead of code editor */}
            {question.question_type === 'text' && (
              <div style={{ marginTop: '2rem' }}>
                <h3 style={{ fontSize: '1.1rem', fontFamily: 'Outfit', color: 'white', marginBottom: '0.75rem' }}>
                  Your Answer
                </h3>
                <textarea 
                  className="form-input" 
                  rows={6}
                  style={{ resize: 'vertical' }}
                  placeholder="Type your response here..."
                  value={textAnswer}
                  onChange={(e) => { setTextAnswer(e.target.value); setConsoleOutput(''); }}
                />
                
                <div style={{ marginTop: '1.5rem', display: 'flex', gap: '1rem' }}>
                  <button 
                    className="btn btn-primary"
                    onClick={() => handleRunOrSubmit(true)}
                    disabled={submitting}
                  >
                    Submit Answer
                  </button>
                </div>

                {consoleOutput && (
                  <div style={{ 
                    marginTop: '1.5rem',
                    backgroundColor: consoleStatus === 'success' ? 'rgba(16, 185, 129, 0.1)' : 'rgba(239, 68, 68, 0.1)',
                    border: `1px solid ${consoleStatus === 'success' ? 'var(--color-success)' : 'var(--color-danger)'}`,
                    borderRadius: '8px',
                    padding: '1rem',
                    color: consoleStatus === 'success' ? '#10b981' : '#f87171',
                    fontSize: '0.95rem'
                  }}>
                    {consoleOutput}
                  </div>
                )}
              </div>
            )}
          </div>

          {/* Submission history list */}
          <div style={{ borderTop: '1px solid rgba(255, 255, 255, 0.08)', paddingTop: '1.5rem' }}>
            <h3 style={{ fontSize: '1.1rem', fontFamily: 'Outfit', color: 'white', marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <History size={16} />
              Previous Attempts
            </h3>
            {pastSubmissions.length === 0 ? (
              <p style={{ color: '#9ca3af', fontSize: '0.85rem' }}>You haven't attempted this question yet.</p>
            ) : (
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem', maxHeight: '180px', overflowY: 'auto' }}>
                {pastSubmissions.map((s, idx) => (
                  <div 
                    key={idx} 
                    style={{ 
                      display: 'flex', justifyContent: 'space-between', alignItems: 'center', 
                      background: 'rgba(255, 255, 255, 0.015)', padding: '0.75rem 1rem', 
                      borderRadius: '8px', border: '1px solid rgba(255, 255, 255, 0.04)'
                    }}
                  >
                    <div>
                      <span className={`badge badge-${s.status === 'passed' ? 'easy' : 'hard'}`} style={{ fontSize: '0.7rem', padding: '0.2rem 0.5rem' }}>
                        {s.status}
                      </span>
                      <span style={{ color: '#9ca3af', fontSize: '0.8rem', marginLeft: '0.5rem' }}>
                        {new Date(s.created_at).toLocaleDateString()} at {new Date(s.created_at).toLocaleTimeString()}
                      </span>
                    </div>
                    <span style={{ fontSize: '0.85rem', color: 'white', fontWeight: 600 }}>
                      Score: {s.score}%
                    </span>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Right Side: Monaco Code Editor & Console */}
        {question.question_type === 'coding' && (
          <div className="right-panel">
            {/* Toolbar (Lang selection & Run/Submit) */}
            <div className="glass-panel" style={{ padding: '0.75rem 1.25rem', borderRadius: '16px 16px 0 0', borderBottom: 'none', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <select 
                  className="form-input" 
                  style={{ padding: '0.4rem 0.8rem', fontSize: '0.85rem', background: '#0b0f19', width: 'auto' }}
                  value={language}
                  onChange={(e) => handleLanguageChange(e.target.value)}
                >
                  <option value="python">Python</option>
                  <option value="javascript">JavaScript</option>
                  <option value="sql">SQL</option>
                  <option value="html">HTML</option>
                  <option value="css">CSS</option>
                  <option value="java">Java (Simulated)</option>
                  <option value="cpp">C++ (Simulated)</option>
                </select>
              </div>

              <div style={{ display: 'flex', gap: '0.75rem' }}>
                <button 
                  className="btn btn-secondary" 
                  style={{ padding: '0.4rem 1rem', fontSize: '0.85rem' }}
                  onClick={() => handleRunOrSubmit(false)}
                  disabled={submitting}
                >
                  <Play size={14} />
                  Run Code
                </button>
                <button 
                  className="btn btn-primary" 
                  style={{ padding: '0.4rem 1.25rem', fontSize: '0.85rem' }}
                  onClick={() => handleRunOrSubmit(true)}
                  disabled={submitting}
                >
                  <CheckCircle size={14} />
                  Submit Code
                </button>
              </div>
            </div>

            {/* Monaco Editor Frame */}
            <div style={{ flex: 1, minHeight: '300px', border: '1px solid var(--border-glass)' }}>
              <Editor
                height="100%"
                language={language}
                theme="vs-dark"
                value={code}
                onChange={(val) => setCode(val)}
                options={{
                  fontSize: 14,
                  minimap: { enabled: false },
                  automaticLayout: true,
                  padding: { top: 12 }
                }}
              />
            </div>

            {/* Output console log */}
            <div className="glass-panel" style={{ borderRadius: '0 0 16px 16px', borderTop: 'none', padding: '1.25rem' }}>
              <h4 style={{ fontSize: '0.85rem', color: '#9ca3af', display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.75rem', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
                <Terminal size={14} />
                Execution Console
              </h4>
              
              <div 
                style={{ 
                  backgroundColor: '#05070c', borderRadius: '8px', padding: '1rem', 
                  fontFamily: 'monospace', fontSize: '0.85rem', color: '#d1d5db', 
                  height: '140px', overflowY: 'auto', border: '1px solid rgba(255, 255, 255, 0.03)',
                  whiteSpace: 'pre-wrap'
                }}
              >
                {consoleOutput || 'Console is idle. Click Run or Submit to execute code.'}
              </div>
            </div>
          </div>
        )}

      </div>
    </div>
  );
}
