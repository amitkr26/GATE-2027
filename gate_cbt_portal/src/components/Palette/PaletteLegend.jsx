import React from 'react';

export default function PaletteLegend({ summary }) {
  return (
    <div className="cbt-palette-legend">
      <div className="legend-grid">
        <div className="legend-item">
          <div className="pal-badge state-answered">{summary.answered}</div>
          <span>Answered</span>
        </div>

        <div className="legend-item">
          <div className="pal-badge state-not-answered">{summary.notAnswered}</div>
          <span>Not Answered</span>
        </div>

        <div className="legend-item">
          <div className="pal-badge state-not-visited">{summary.notVisited}</div>
          <span>Not Visited</span>
        </div>

        <div className="legend-item">
          <div className="pal-badge state-marked">{summary.marked}</div>
          <span>Marked for Review</span>
        </div>
      </div>

      <div style={{ marginTop: '8px' }}>
        <div className="legend-item">
          <div className="pal-badge state-ans-marked">{summary.answeredAndMarked}</div>
          <span style={{ fontSize: '11px', lineHeight: '1.2' }}>
            Ans. & Marked for Review (will be evaluated)
          </span>
        </div>
      </div>
    </div>
  );
}
