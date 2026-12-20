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
import { gradePaper } from '../../scoring.js';
import { hasReliableWorkedSolution, answerKeyLabel } from '../../contentQuality.js';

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

  // One shared scoring algorithm is also exercised by unit tests.
  const evaluatedResults = useMemo(
    () => gradePaper(questions, userAnswers, questionStates),
    [questions, userAnswers, questionStates]
  );

  const subjectBreakdown = useMemo(() => {
    const bySubject = new Map();
    for (const q of evaluatedResults.items) {
      const name = q.subject || 'Unclassified';
      if (!bySubject.has(name)) bySubject.set(name, { name, questions: 0, maxMarks: 0, scored: 0, correct: 0, wrong: 0, skipped: 0, mta: 0 });
      const row = bySubject.get(name);
      row.questions++;
      row.maxMarks += q.marks || 0;
      row.scored += q.scoreAwarded;
      if (q.isMTA) row.mta++;
      else if (!q.isAttempted) row.skipped++;
      else if (q.isCorrect) row.correct++;
      else row.wrong++;
    }
    return [...bySubject.values()].sort((a, b) => b.wrong - a.wrong || a.name.localeCompare(b.name));
  }, [evaluatedResults.items]);

  // Filter items
  const filteredList = useMemo(() => {
    return evaluatedResults.items.filter(item => {
      if (filter === 'CORRECT') return item.isAttempted && item.isCorrect && !item.isMTA;
      if (filter === 'WRONG') return item.isAttempted && !item.isCorrect && !item.isMTA;
      if (filter === 'UNATTEMPTED') return !item.isAttempted && !item.isMTA;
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
            <p className="results-subtitle">Practice evaluation using GATE marking rules; answer-key provenance may be provisional</p>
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
              Raw practice marks (not normalized GATE score)
            </div>
          </div>

          <div className="score-card highlight-accuracy">
            <div className="score-card-label">Accuracy</div>
            <div className="score-card-val">{evaluatedResults.accuracy}%</div>
            <div style={{ fontSize: '11px', color: '#718096', marginTop: '4px' }}>
              Accuracy excludes Marks-to-All questions
            </div>
          </div>

          <div className="score-card highlight-correct">
            <div className="score-card-label">Correct Answers</div>
            <div className="score-card-val">{evaluatedResults.correctCount}</div>
            <div style={{ fontSize: '11px', color: '#276749', marginTop: '4px' }}>
              +{evaluatedResults.items.filter(x => x.isCorrect && !x.isMTA).reduce((acc, q) => acc + q.marks, 0)} Marks Earned
            </div>
          </div>

          {evaluatedResults.mtaCount > 0 && (
            <div className="score-card">
              <div className="score-card-label">Marks to All</div>
              <div className="score-card-val">{evaluatedResults.mtaCount}</div>
              <div style={{fontSize:11,color:'#718096',marginTop:4}}>Already included in total score; not counted in accuracy</div>
            </div>
          )}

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

        <section style={{background:'#fff',border:'1px solid #d8e2ea',borderRadius:10,padding:'20px',marginBottom:24}}>
          <h2 style={{fontSize:18,color:'#183858',marginBottom:8}}>Where to revise — subject-level breakdown</h2>
          <p style={{fontSize:12,color:'#64748b',marginBottom:16,lineHeight:1.6}}>Prioritize the subjects with incorrect answers. Marks are raw test scores; this is not a GATE rank or official exam prediction.</p>
          <div style={{overflowX:'auto'}}>
            <table style={{width:'100%',borderCollapse:'collapse',fontSize:13,textAlign:'left'}}>
              <thead><tr style={{background:'#f1f5f9',color:'#36516c'}}>
                {['Subject','Questions','Raw marks','Correct','Wrong','Skipped','MTA'].map(x=><th key={x} style={{padding:'10px 8px'}}>{x}</th>)}
              </tr></thead>
              <tbody>{subjectBreakdown.map(row => <tr key={row.name} style={{borderBottom:'1px solid #e2e8f0'}}>
                <td style={{padding:'10px 8px',fontWeight:700,color:'#1e3a5f'}}>{row.name}</td>
                <td style={{padding:'10px 8px'}}>{row.questions}</td>
                <td style={{padding:'10px 8px'}}>{Number(row.scored.toFixed(2))} / {row.maxMarks}</td>
                <td style={{padding:'10px 8px'}}>{row.correct}</td>
                <td style={{padding:'10px 8px',color:row.wrong?'#b42318':'inherit'}}>{row.wrong}</td>
                <td style={{padding:'10px 8px'}}>{row.skipped}</td>
                <td style={{padding:'10px 8px'}}>{row.mta}</td>
              </tr>)}</tbody>
            </table>
          </div>
        </section>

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
            if (q.isMTA) {
              statusBadge = <span className="review-status-badge badge-correct">Marks to All (+{q.marks})</span>;
            } else if (!q.isAttempted) {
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
                    <span className="ans-comp-label">Supplied answer key:</span>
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
                    <span>{hasReliableWorkedSolution(q.solution) ? 'Available explanation (source audit pending):' : 'Worked solution unavailable:'}</span>
                  </div>
                  <div className="derivation-text">
                    {hasReliableWorkedSolution(q.solution) ? q.solution : 'A question-specific validated derivation has not yet been supplied for this record.'}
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
