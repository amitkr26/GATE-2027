import React from 'react';
import PaletteLegend from './PaletteLegend';
import { FileText, HelpCircle, Send } from 'lucide-react';

export default function QuestionPalette({
  questions,
  currentIndex,
  questionStates,
  onSelectQuestion,
  onOpenQuestionPaper,
  onOpenInstructions,
  onSubmitTest,
  summary
}) {
  return (
    <aside className="cbt-palette-sidebar">
      {/* 5-Color NTA Legend */}
      <PaletteLegend summary={summary} />

      {/* Palette Title Header */}
      <div className="palette-heading">
        Question Palette ({questions.length} Questions)
      </div>

      {/* Numbered Questions Grid */}
      <div className="palette-scroll-area">
        <div className="palette-grid">
          {questions.map((q, idx) => {
            const state = questionStates[idx] || 'not-visited';
            const isActive = idx === currentIndex;
            
            // Map state string to authentic CSS class
            let stateClass = 'state-not-visited';
            if (state === 'answered') stateClass = 'state-answered';
            else if (state === 'not-answered') stateClass = 'state-not-answered';
            else if (state === 'marked') stateClass = 'state-marked';
            else if (state === 'answered-marked') stateClass = 'state-ans-marked';

            return (
              <button
                key={q.id || idx}
                type="button"
                className={`pal-q-btn pal-badge ${stateClass} ${isActive ? 'active-q' : ''}`}
                onClick={() => onSelectQuestion(idx)}
                title={`Go to Question ${idx + 1}`}
              >
                {idx + 1}
              </button>
            );
          })}
        </div>
      </div>

      {/* Palette Utilities & Submit Footer */}
      <div className="palette-sidebar-footer">
        <div className="pal-util-row">
          <button 
            type="button" 
            className="pal-util-btn"
            onClick={onOpenQuestionPaper}
            title="View entire question paper"
          >
            <FileText size={13} style={{ display: 'inline', marginRight: '4px', verticalAlign: 'middle' }} />
            Question Paper
          </button>
          
          <button 
            type="button" 
            className="pal-util-btn"
            onClick={onOpenInstructions}
            title="View exam instructions"
          >
            <HelpCircle size={13} style={{ display: 'inline', marginRight: '4px', verticalAlign: 'middle' }} />
            Instructions
          </button>
        </div>

        <button 
          type="button" 
          className="pal-submit-btn"
          onClick={onSubmitTest}
        >
          <Send size={14} style={{ display: 'inline', marginRight: '6px', verticalAlign: 'middle' }} />
          Submit Examination
        </button>
      </div>
    </aside>
  );
}
