import React from 'react';
import { ChevronLeft, ChevronRight, Check, RotateCcw, Flag } from 'lucide-react';

export default function ExamFooter({
  onSaveAndNext,
  onClearResponse,
  onMarkForReview,
  onPrev,
  onNext,
  canPrev,
  canNext,
  hasAnswer
}) {
  return (
    <footer className="cbt-footer">
      <div className="footer-left">
        {/* Save & Next: Green */}
        <button
          type="button"
          className="btn-action-cbt btn-save-next"
          onClick={onSaveAndNext}
          title="Save response and navigate to next question"
        >
          <Check size={16} />
          <span>Save & Next</span>
        </button>

        {/* Clear Response */}
        <button
          type="button"
          className="btn-action-cbt btn-clear"
          onClick={onClearResponse}
          disabled={!hasAnswer}
          style={{ opacity: hasAnswer ? 1 : 0.6 }}
          title="Clear current selection"
        >
          <RotateCcw size={14} />
          <span>Clear Response</span>
        </button>

        {/* Mark for Review & Next */}
        <button
          type="button"
          className="btn-action-cbt btn-mark-review"
          onClick={onMarkForReview}
          title="Mark this question for review and move to next"
        >
          <Flag size={14} />
          <span>Mark for Review & Next</span>
        </button>
      </div>

      <div className="footer-right">
        <button
          type="button"
          className="btn-action-cbt btn-nav-cbt"
          onClick={onPrev}
          disabled={!canPrev}
          title="Previous Question"
        >
          <ChevronLeft size={16} />
          <span>Previous</span>
        </button>

        <button
          type="button"
          className="btn-action-cbt btn-nav-cbt"
          onClick={onNext}
          disabled={!canNext}
          title="Next Question"
        >
          <span>Next</span>
          <ChevronRight size={16} />
        </button>
      </div>
    </footer>
  );
}
