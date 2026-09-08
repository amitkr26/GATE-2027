import React from 'react';

export default function SectionNav({ 
  sections = [], 
  activeSection, 
  onSelectSection, 
  currentQuestion 
}) {
  const qType = currentQuestion?.type || "MCQ";
  const marks = currentQuestion?.marks || 1;
  const negMarks = qType === "MCQ" ? (marks === 1 ? "0.33" : "0.66") : "0";

  return (
    <div className="cbt-section-bar">
      <div className="cbt-section-tabs">
        {sections.map((sec, idx) => (
          <button
            key={sec.id || idx}
            className={`cbt-sec-tab ${activeSection === sec.id ? 'active' : ''}`}
            onClick={() => onSelectSection(sec.id)}
          >
            {sec.name} ({sec.count})
          </button>
        ))}
      </div>

      <div className="cbt-section-meta">
        <span className="badge-type">{qType}</span>
        <div className="cbt-mark-badge">
          <span>Marks for correct:</span>
          <span className="badge-pos">+{marks}.00</span>
        </div>
        <div className="cbt-mark-badge">
          <span>Negative Marks:</span>
          <span className="badge-neg">-{negMarks}</span>
        </div>
      </div>
    </div>
  );
}
