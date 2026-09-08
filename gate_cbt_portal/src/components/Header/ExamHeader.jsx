import React from 'react';
import { Calculator, Clock, LogOut } from 'lucide-react';

export default function ExamHeader({ 
  title, 
  paperName, 
  timeLeft, 
  isUntimed, 
  onToggleCalculator, 
  onExit,
  candidateName = "Amit (Candidate)",
  candidateRoll = "GATE27-EC-8401" 
}) {
  const formatTime = (seconds) => {
    if (isUntimed) return "UNTIMED STUDY";
    const h = Math.floor(seconds / 3600);
    const m = Math.floor((seconds % 3600) / 60);
    const s = seconds % 60;
    return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  };

  const isLowTime = !isUntimed && timeLeft <= 300; // < 5 mins
  const isMedTime = !isUntimed && timeLeft <= 900 && timeLeft > 300; // < 15 mins

  return (
    <header className="cbt-header">
      <div className="cbt-header-left">
        <div className="cbt-gate-badge">GATE CBT</div>
        <div>
          <div className="cbt-exam-title">{title || "GATE 2027 COMPUTER BASED TEST"}</div>
          <div className="cbt-paper-title">{paperName || "Electronics and Communication Engineering (EC)"}</div>
        </div>
      </div>

      <div className="cbt-header-center">
        <div className="cbt-timer-box">
          <Clock size={16} color="#cbd5e0" />
          <div>
            <div className="cbt-timer-label">Time Remaining</div>
            <div className={`cbt-timer-val ${isLowTime ? 'critical' : (isMedTime ? 'warning' : '')}`}>
              {formatTime(timeLeft)}
            </div>
          </div>
        </div>

        <button 
          className="cbt-calc-btn" 
          onClick={onToggleCalculator}
          title="Open Official Virtual Scientific Calculator"
        >
          <Calculator size={16} />
          <span>Calculator</span>
        </button>
      </div>

      <div className="cbt-header-right">
        <div className="cbt-candidate-info">
          <svg className="cbt-avatar" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
            <rect width="40" height="40" rx="4" fill="#e2e8f0"/>
            <circle cx="20" cy="15" r="7" fill="#4a5568"/>
            <path d="M7 36C7 28.8203 12.8203 23 20 23C27.1797 23 33 28.8203 33 36" fill="#4a5568"/>
          </svg>
          <div className="cbt-candidate-text">
            <span className="cbt-cand-name">{candidateName}</span>
            <span className="cbt-cand-roll">{candidateRoll}</span>
          </div>
        </div>

        <button className="cbt-exit-btn" onClick={onExit} title="Exit to Practice Launchpad">
          <LogOut size={14} />
          <span>Exit</span>
        </button>
      </div>
    </header>
  );
}
