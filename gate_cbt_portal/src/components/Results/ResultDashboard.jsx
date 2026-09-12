import React, { useState, useMemo } from 'react';
import { 
  Award, 
  RotateCcw, 
  ArrowLeft, 
  Bookmark, 
  BookmarkCheck, 
  HelpCircle,
  Printer
} from 'lucide-react';
import '../../styles/results.css';

export default function ResultDashboard({
  testTitle,
  questions,
  userAnswers,
  questionStates,
  bookmarks,
  onToggleBookmark,
  onReturnToLaunchpad,
  onReattemptIncorrect
}) {
  const [filter, setFilter] = useState('ALL'); // 'ALL' | 'CORRECT' | 'WRONG' | 'UNATTEMPTED'

  // Evaluate scores for all questions
  const evaluatedResults = useMemo(() => {
    let totalMarks = 0;
    const maxMarks = questions.reduce((acc, q) => acc + (q.marks || 1), 0);
    let correctCount = 0;
    let wrongCount = 0;
    let unattemptedCount = 0;
    let negMarksTotal = 0;

    const items = [];
    for (let idx = 0; idx < questions.length; idx++) {
      const q = questions[idx];
      const uAns = userAnswers[idx];
      const marks = q.marks || 1;

      let isAttempted = false;
      let isCorrect = false;
      let scoreAwarded = 0;

      const cleanA = String(q.answer || '').replace(/[‐–—−]/g, '-').trim();
      const isMTA = cleanA.toUpperCase() === 'MTA' || cleanA.toLowerCase().includes('marks to all');
      const hasAnswer = uAns !== undefined && uAns !== null && uAns !== '' && (!Array.isArray(uAns) || uAns.length > 0);

      if (isMTA) {
        // Official GATE Rule: Marks to All awards full marks to all candidates
        isAttempted = hasAnswer;
        isCorrect = true;
        scoreAwarded = marks;
      } else if (hasAnswer) {
        isAttempted = true;

        if (q.type === 'MCQ') {
          const cleanU = String(uAns).trim().toUpperCase();
          const acceptableKeys = cleanA.split(/[\s,;]+|\bor\b/i).map(x => x.trim().toUpperCase()).filter(Boolean);
          if (cleanU === cleanA.toUpperCase() || acceptableKeys.includes(cleanU)) {
            isCorrect = true;
            scoreAwarded = marks;
          } else {
            isCorrect = false;
            const penalty = marks === 1 ? 0.33 : 0.66;
            scoreAwarded = -penalty;
            negMarksTotal += penalty;
          }
        } else if (q.type === 'MSQ') {
          const uList = Array.isArray(uAns) ? uAns.map(x => String(x).trim().toUpperCase()).sort() : [];
          const aList = cleanA.split(/[,; ]+/).map(x => x.trim().toUpperCase()).sort();
          if (uList.length > 0 && uList.join('') === aList.join('')) {
            isCorrect = true;
            scoreAwarded = marks;
          } else {
            isCorrect = false;
            scoreAwarded = 0; // No negative for MSQ
          }
        } else if (q.type === 'NAT') {
          const cleanU = String(uAns).replace(/[‐–—−]/g, '-').trim();
          const uNum = parseFloat(cleanU);
          
          let matched = false;
          if (!isNaN(uNum)) {
            const subRanges = cleanA.split(';').map(s => s.trim()).filter(Boolean);
            for (const sub of subRanges) {
              if (sub.includes('to') || sub.includes(':')) {
                const delimiter = sub.includes('to') ? 'to' : ':';
                const [low, high] = sub.split(delimiter).map(x => parseFloat(x.trim()));
                if (!isNaN(low) && !isNaN(high)) {
                  const minVal = Math.min(low, high);
                  const maxVal = Math.max(low, high);
                  if (uNum >= minVal - 0.001 && uNum <= maxVal + 0.001) {
                    matched = true;
                    break;
                  }
                }
              } else {
                const exactA = parseFloat(sub);
                if (!isNaN(exactA) && Math.abs(uNum - exactA) < 0.05) {
                  matched = true;
                  break;
                }
              }
            }
          }

          if (matched) {
            isCorrect = true;
            scoreAwarded = marks;
          } else {
            isCorrect = false;
            scoreAwarded = 0; // No negative for NAT
          }
        }
      } else {
        isAttempted = false;
        unattemptedCount++;
      }

      if (isAttempted) {
        if (isCorrect) correctCount++;
        else wrongCount++;
      } else if (isMTA) {
        correctCount++;
      }

      totalMarks += scoreAwarded;

      items.push({
        ...q,
        originalIndex: idx,
        userAnswer: uAns,
        isAttempted,
        isCorrect,
        scoreAwarded,
        state: questionStates[idx]
      });
    }

    const accuracy = (correctCount + wrongCount) > 0 
      ? Math.round((correctCount / (correctCount + wrongCount)) * 100) 
      : 0;

    return {
      items,
      totalMarks: Number(totalMarks.toFixed(2)),
      maxMarks,
      correctCount,
      wrongCount,
      unattemptedCount,
      negMarksTotal: Number(negMarksTotal.toFixed(2)),
      accuracy
    };
  }, [questions, userAnswers, questionStates]);

  // Filter items
  const filteredList = useMemo(() => {
    return evaluatedResults.items.filter(item => {
      if (filter === 'CORRECT') return item.isAttempted && item.isCorrect;
      if (filter === 'WRONG') return item.isAttempted && !item.isCorrect;
      if (filter === 'UNATTEMPTED') return !item.isAttempted;
      return true;
    });
  }, [evaluatedResults.items, filter]);

  return (
    <div className="results-container">
      {/* Header */}
      <div className="results-header">
        <div className="results-header-inner">
          <div>
            <div style={{ display: 'inline-flex', alignItems: 'center', gap: '6px', background: 'rgba(255,255,255,0.15)', padding: '2px 8px', borderRadius: '4px', fontSize: '11px', fontWeight: 700, marginBottom: '6px' }}>
              <Award size={13} /> PERFORMANCE SCORECARD
            </div>
            <h1 className="results-title">{testTitle}</h1>
            <p className="results-subtitle">Verified Evaluation as per IIT GATE Scoring System</p>
          </div>

          <div style={{ display: 'flex', gap: '10px' }}>
            <button
              type="button"
              className="pal-util-btn"
              style={{ background: '#ffffff', color: '#1a365d', fontWeight: 700, padding: '8px 16px', display: 'flex', alignItems: 'center', gap: '6px' }}
              onClick={() => window.print()}
            >
              <Printer size={16} /> Print / Save PDF
            </button>
            <button
              type="button"
              className="pal-util-btn"
              style={{ background: '#ffffff', color: '#1a365d', fontWeight: 700, padding: '8px 16px', display: 'flex', alignItems: 'center', gap: '6px' }}
              onClick={onReturnToLaunchpad}
            >
              <ArrowLeft size={16} /> Back to Practice
            </button>
          </div>
        </div>
      </div>

      <main className="results-body">
        {/* Scorecard Metrics */}
        <div className="scorecard-grid">
          <div className="score-card highlight-score">
            <div className="score-card-label">Total Score</div>
            <div className="score-card-val">{evaluatedResults.totalMarks} / {evaluatedResults.maxMarks}</div>
            <div style={{ fontSize: '11px', color: '#718096', marginTop: '4px' }}>
              GATE Scaled Marks
            </div>
          </div>

          <div className="score-card highlight-accuracy">
            <div className="score-card-label">Accuracy</div>
            <div className="score-card-val">{evaluatedResults.accuracy}%</div>
            <div style={{ fontSize: '11px', color: '#718096', marginTop: '4px' }}>
              Attempt Precision
            </div>
          </div>

          <div className="score-card highlight-correct">
            <div className="score-card-label">Correct Answers</div>
            <div className="score-card-val">{evaluatedResults.correctCount}</div>
            <div style={{ fontSize: '11px', color: '#276749', marginTop: '4px' }}>
              +{evaluatedResults.items.filter(x => x.isCorrect).reduce((acc, q) => acc + q.marks, 0)} Marks Earned
            </div>
          </div>

          <div className="score-card highlight-wrong">
            <div className="score-card-label">Incorrect Answers</div>
            <div className="score-card-val">{evaluatedResults.wrongCount}</div>
            <div style={{ fontSize: '11px', color: '#9b2c2c', marginTop: '4px' }}>
              -{evaluatedResults.negMarksTotal} Negative Penalty
            </div>
          </div>

          <div className="score-card">
            <div className="score-card-label">Unattempted</div>
            <div className="score-card-val">{evaluatedResults.unattemptedCount}</div>
            <div style={{ fontSize: '11px', color: '#718096', marginTop: '4px' }}>
              0 Marks (No Penalty)
            </div>
          </div>
        </div>

        {/* Filter Controls Bar */}
        <div className="review-controls-bar">
          <div className="filter-pills">
            <button
              type="button"
              className={`filter-pill ${filter === 'ALL' ? 'active' : ''}`}
              onClick={() => setFilter('ALL')}
            >
              All Questions ({evaluatedResults.items.length})
            </button>
            <button
              type="button"
              className={`filter-pill ${filter === 'CORRECT' ? 'active' : ''}`}
              onClick={() => setFilter('CORRECT')}
            >
              Correct ({evaluatedResults.correctCount})
            </button>
            <button
              type="button"
              className={`filter-pill ${filter === 'WRONG' ? 'active' : ''}`}
              onClick={() => setFilter('WRONG')}
            >
              Incorrect ({evaluatedResults.wrongCount})
            </button>
            <button
              type="button"
              className={`filter-pill ${filter === 'UNATTEMPTED' ? 'active' : ''}`}
              onClick={() => setFilter('UNATTEMPTED')}
            >
              Unattempted ({evaluatedResults.unattemptedCount})
            </button>
          </div>

          {evaluatedResults.wrongCount > 0 && onReattemptIncorrect && (
            <button
              type="button"
              className="btn-action-cbt btn-save-next"
              style={{ fontSize: '12px', height: '34px' }}
              onClick={() => {
                const incorrectPool = evaluatedResults.items
                  .filter(x => x.isAttempted && !x.isCorrect)
                  .map(x => ({ ...x }));
                onReattemptIncorrect(incorrectPool);
              }}
            >
              <RotateCcw size={14} /> Re-attempt {evaluatedResults.wrongCount} Incorrect
            </button>
          )}
        </div>

        {/* Question Review Cards */}
        <div>
          {filteredList.map((q, idx) => {
            const isBookmarked = bookmarks.includes(q.id);
            let statusBadge = null;
            if (!q.isAttempted) {
              statusBadge = <span className="review-status-badge badge-unattempted">Unattempted</span>;
            } else if (q.isCorrect) {
              statusBadge = <span className="review-status-badge badge-correct">Correct (+{q.marks})</span>;
            } else {
              statusBadge = <span className="review-status-badge badge-incorrect">Incorrect ({q.scoreAwarded})</span>;
            }

            return (
              <div key={q.id || idx} className="review-card">
                <div className="review-card-head">
                  <div>
                    <span className="review-q-title">
                      Question {q.originalIndex + 1} | GATE {q.year} (Q.{q.qn})
                    </span>
                    <span style={{ fontSize: '12px', color: '#718096', marginLeft: '12px' }}>
                      {q.subject} • {q.topic} • {q.type} ({q.marks} Mark{q.marks > 1 ? 's' : ''})
                    </span>
                  </div>

                  <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                    {statusBadge}
                    <button
                      type="button"
                      onClick={() => onToggleBookmark(q.id)}
                      className="pal-util-btn"
                      style={{ 
                        display: 'flex', 
                        alignItems: 'center', 
                        gap: '4px',
                        color: isBookmarked ? '#d69e2e' : '#718096',
                        borderColor: isBookmarked ? '#d69e2e' : '#cbd5e0'
                      }}
                      title="Bookmark question"
                    >
                      {isBookmarked ? <BookmarkCheck size={14} /> : <Bookmark size={14} />}
                      <span>{isBookmarked ? 'Bookmarked' : 'Bookmark'}</span>
                    </button>
                  </div>
                </div>

                {/* Problem Statement */}
                <div style={{ fontSize: '14px', lineHeight: '1.6', color: '#2d3748', whiteSpace: 'pre-line' }}>
                  {q.text}
                </div>

                {/* Diagram if present */}
                {q.image && (
                  <div style={{ margin: '12px 0', textAlign: 'center' }}>
                    <img 
                      src={q.image} 
                      alt={`Diagram for Q.${q.originalIndex + 1}`}
                      style={{ maxWidth: '100%', maxHeight: '240px', border: '1px solid #cbd5e0', borderRadius: '4px' }}
                    />
                  </div>
                )}

                {/* Options if MCQ/MSQ */}
                {q.options && q.options.length > 0 && (
                  <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '8px', margin: '12px 0', fontSize: '13px' }}>
                    {q.options.map(opt => {
                      const isCorrectOpt = Array.isArray(q.answer) 
                        ? q.answer.includes(opt.key)
                        : String(q.answer).trim().toUpperCase() === opt.key;
                      const isUserSelected = Array.isArray(q.userAnswer)
                        ? q.userAnswer.includes(opt.key)
                        : q.userAnswer === opt.key;

                      let border = '#e2e8f0';
                      let bg = '#ffffff';
                      if (isCorrectOpt) {
                        border = '#38a169';
                        bg = '#f0fff4';
                      }
                      if (isUserSelected && !isCorrectOpt) {
                        border = '#e53e3e';
                        bg = '#fff5f5';
                      }

                      return (
                        <div key={opt.key} style={{ border: `1.5px solid ${border}`, background: bg, padding: '8px 12px', borderRadius: '6px' }}>
                          <strong>({opt.key})</strong> {opt.text}
                          {isCorrectOpt && <span style={{ color: '#276749', fontWeight: 700, marginLeft: '6px' }}>✓ Correct Key</span>}
                          {isUserSelected && !isCorrectOpt && <span style={{ color: '#9b2c2c', fontWeight: 700, marginLeft: '6px' }}>✗ Your Choice</span>}
                        </div>
                      );
                    })}
                  </div>
                )}

                {/* Answer Comparison Banner */}
                <div className="review-ans-comparison">
                  <div className="ans-comp-item">
                    <span className="ans-comp-label">Your Response:</span>
                    <span className={`ans-comp-val ${q.isAttempted ? (q.isCorrect ? 'val-correct' : 'val-wrong') : ''}`}>
                      {q.isAttempted ? (Array.isArray(q.userAnswer) ? q.userAnswer.join(', ') : String(q.userAnswer)) : 'Not Attempted'}
                    </span>
                  </div>

                  <div className="ans-comp-item">
                    <span className="ans-comp-label">Official IIT Key:</span>
                    <span className="ans-comp-val val-correct">
                      {q.answer}
                    </span>
                  </div>

                  <div className="ans-comp-item">
                    <span className="ans-comp-label">Marks Awarded:</span>
                    <span className="ans-comp-val">
                      {q.scoreAwarded > 0 ? `+${q.scoreAwarded}` : q.scoreAwarded}
                    </span>
                  </div>
                </div>

                {/* Derivation Box */}
                <div className="derivation-box">
                  <div className="derivation-title">
                    <HelpCircle size={15} />
                    <span>Verified Step-by-Step Analytical Derivation:</span>
                  </div>
                  <div className="derivation-text">
                    {q.solution}
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </main>
    </div>
  );
}
