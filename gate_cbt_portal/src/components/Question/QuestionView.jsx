import React, { useState } from 'react';
import NatKeypad from './NatKeypad';
import { hasReliableWorkedSolution, answerKeyLabel } from '../../contentQuality.js';
import { CheckCircle2, Bookmark, BookmarkCheck, HelpCircle, FileText } from 'lucide-react';

export default function QuestionView({
  question,
  questionNumber,
  totalQuestions,
  currentAnswer,
  onAnswerChange,
  isStudyMode,
  showSolution,
  onToggleSolution,
  isBookmarked,
  onToggleBookmark
}) {
  const [isZoomed, setIsZoomed] = useState(false);

  if (!question) {
    return <div className="cbt-question-area">Loading question...</div>;
  }

  const isMcq = question.type === 'MCQ';
  const isMsq = question.type === 'MSQ';
  const isNat = question.type === 'NAT';

  const isBoilerplateText = question.text && (
    question.text.startsWith('[GATE ') ||
    question.text.includes('Standard GATE') ||
    question.text.includes('(Scanned Original Paper)') ||
    question.text.includes('(Official Scanned Paper)')
  );

  const isGenericOptions = (question.options || []).length === 4 && (question.options || []).every(opt => {
    const t = (opt.text || '').trim().toLowerCase();
    const k = opt.key.toLowerCase();
    return !t || t === `option ${k}` || t === `(${k})` || t === `option (${k})` || t === `option${k}`;
  });

  const handleMsqToggle = (key) => {
    let list = Array.isArray(currentAnswer) ? [...currentAnswer] : [];
    if (list.includes(key)) {
      list = list.filter(k => k !== key);
    } else {
      list.push(key);
    }
    onAnswerChange(list);
  };

  return (
    <div className="cbt-question-area">
      {/* Top Question Header */}
      <div className="cbt-q-header">
        <div>
          <div className="cbt-q-num">
            Question No. {questionNumber}
          </div>
          <div className="cbt-q-submeta">
            <span><strong>Year:</strong> GATE {question.year} (Q.{question.qn})</span>
            <span>•</span>
            <span><strong>Subject:</strong> {question.subject}</span>
            <span>•</span>
            <span><strong>Topic:</strong> {question.topic}</span>
          </div>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
          <button
            type="button"
            onClick={onToggleBookmark}
            className="pal-util-btn"
            style={{ 
              display: 'flex', 
              alignItems: 'center', 
              gap: '4px',
              color: isBookmarked ? '#d69e2e' : '#718096',
              borderColor: isBookmarked ? '#d69e2e' : '#cbd5e0'
            }}
            title="Bookmark for later revision"
          >
            {isBookmarked ? <BookmarkCheck size={16} /> : <Bookmark size={16} />}
            <span>{isBookmarked ? 'Bookmarked' : 'Bookmark'}</span>
          </button>

          <span style={{ fontSize: '12px', color: '#718096', fontWeight: 600 }}>
            Q {questionNumber} of {totalQuestions}
          </span>
        </div>
      </div>

      {/* Question Body */}
      <div className="cbt-q-body">
        {isBoilerplateText ? (
          <div className="cbt-q-card-banner">
            <FileText size={16} />
            <span>Source image card: inspect the displayed document for the complete statement, mathematical notation, diagrams and options.</span>
          </div>
        ) : (
          <div className="cbt-q-text">
            {question.text}
          </div>
        )}

        {/* Diagram Image (if exists) */}
        {question.image && (
          <div className="cbt-diagram-wrap">
            <img 
              src={question.image} 
              alt={`Diagram for Question ${questionNumber}`}
              className="cbt-diagram-img"
              onClick={() => setIsZoomed(true)}
              title="Click to zoom image"
            />
          </div>
        )}

        {/* Zoom Modal */}
        {isZoomed && question.image && (
          <div className="cbt-modal-backdrop" onClick={() => setIsZoomed(false)}>
            <div 
              className="cbt-modal-card" 
              style={{ maxWidth: '92vw', maxHeight: '92vh', background: '#ffffff', padding: '16px' }}
              onClick={(e) => e.stopPropagation()}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px' }}>
                <strong style={{ color: '#1a365d' }}>Question Diagram Preview</strong>
                <button 
                  style={{ border: 'none', background: 'transparent', cursor: 'pointer', fontSize: '18px', fontWeight: 'bold' }} 
                  onClick={() => setIsZoomed(false)}
                >
                  ✕
                </button>
              </div>
              <div style={{ display: 'flex', justifyContent: 'center', overflow: 'auto' }}>
                <img 
                  src={question.image} 
                  alt="Zoomed Diagram" 
                  style={{ maxWidth: '100%', maxHeight: '82vh', objectFit: 'contain' }}
                />
              </div>
            </div>
          </div>
        )}

        {/* Options / Answer Input */}
        <div style={{ marginTop: '20px' }}>
          <div style={{ fontSize: '13px', fontWeight: 700, color: '#4a5568', marginBottom: '8px' }}>
            {isMcq && "Choose the correct option (Select one):"}
            {isMsq && "Select one or more correct options (MSQ):"}
            {isNat && "Enter the exact numerical value below:"}
          </div>

          {/* MCQ Options: Compact bar when options are on image card, else full options */}
          {isMcq && isGenericOptions && (
            <div className="cbt-compact-opt-container">
              <div className="cbt-compact-label">Select Option based on Question Card above:</div>
              <div className="cbt-compact-opt-row">
                {['A', 'B', 'C', 'D'].map((key) => {
                  const isSelected = currentAnswer === key;
                  return (
                    <button
                      key={key}
                      type="button"
                      className={`cbt-compact-btn ${isSelected ? 'selected' : ''}`}
                      onClick={() => onAnswerChange(key)}
                    >
                      <span className="cbt-compact-radio">{isSelected ? '●' : '○'}</span>
                      <span className="cbt-compact-key">Option ({key})</span>
                    </button>
                  );
                })}
              </div>
            </div>
          )}

          {isMcq && !isGenericOptions && (
            <div className="cbt-options-grid">
              {(question.options || []).map((opt) => {
                const isSelected = currentAnswer === opt.key;
                return (
                  <label 
                    key={opt.key}
                    className={`cbt-option-item ${isSelected ? 'selected' : ''}`}
                     >
                    <input 
                      type="radio"
                      name={`question_${question.id}`}
                      checked={isSelected}
                      onChange={() => onAnswerChange(opt.key)}
                      className="cbt-opt-radio"
                    />
                    <span className="cbt-opt-key">({opt.key})</span>
                    <span className="cbt-opt-text">{opt.text}</span>
                  </label>
                );
              })}
            </div>
          )}

          {/* MSQ Checkbox Options */}
          {isMsq && (
            <div className="cbt-options-grid">
              {(question.options && question.options.length > 0 
                ? question.options 
                : [
                    { key: 'A', text: 'Option A' },
                    { key: 'B', text: 'Option B' },
                    { key: 'C', text: 'Option C' },
                    { key: 'D', text: 'Option D' }
                  ]
              ).map((opt) => {
                const isSelected = Array.isArray(currentAnswer) && currentAnswer.includes(opt.key);
                return (
                  <label 
                    key={opt.key}
                    className={`cbt-option-item ${isSelected ? 'selected' : ''}`}
                    
                  >
                    <input 
                      type="checkbox"
                      checked={isSelected}
                      onChange={() => handleMsqToggle(opt.key)}
                      className="cbt-opt-radio"
                    />
                    <span className="cbt-opt-key">({opt.key})</span>
                    <span className="cbt-opt-text">{opt.text}</span>
                  </label>
                );
              })}
            </div>
          )}

          {/* NAT Virtual Keypad */}
          {isNat && (
            <NatKeypad 
              value={currentAnswer || ''}
              onChange={(val) => onAnswerChange(val)}
            />
          )}
        </div>

        {/* Study Mode Immediate Solution Derivation */}
        {isStudyMode && (
          <div style={{ marginTop: '24px' }}>
            <button
              type="button"
              className="btn-action-cbt btn-check-sol"
              onClick={onToggleSolution}
              style={{ display: 'flex', alignItems: 'center', gap: '6px' }}
            >
              <HelpCircle size={16} />
              <span>{showSolution ? 'Hide Solution' : 'View supplied answer / available explanation'}</span>
            </button>

            {showSolution && (
              <div className="cbt-study-sol-box">
                <div className="cbt-sol-header">
                  <CheckCircle2 size={18} color="#2f855a" />
                  <span>{answerKeyLabel}: {question.answer}</span>
                </div>
                <div className="cbt-sol-body">
                  <strong>{hasReliableWorkedSolution(question.solution) ? 'Available explanation (not independently certified):' : 'Worked explanation pending source verification'}</strong>
                  <div style={{ marginTop: '6px' }}>{hasReliableWorkedSolution(question.solution) ? question.solution : 'No question-specific verified derivation is currently available. Check the original PDF, formula and official answer key before relying on this response.'}</div>
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
