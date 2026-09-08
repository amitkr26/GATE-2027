import React from 'react';
import { X, CheckCircle, AlertTriangle, HelpCircle } from 'lucide-react';

export default function InstructionsModal({ isOpen, onClose }) {
  if (!isOpen) return null;

  return (
    <div className="cbt-modal-backdrop">
      <div className="cbt-modal-card" style={{ maxWidth: '750px' }}>
        <div className="cbt-modal-header">
          <div>General Instructions: GATE Computer Based Test (CBT)</div>
          <button className="cbt-modal-close" onClick={onClose}><X size={20} /></button>
        </div>

        <div className="cbt-modal-body">
          <h4 style={{ color: '#1a365d', marginBottom: '8px' }}>Standard NTA / GATE Examination Guidelines</h4>
          <p style={{ marginBottom: '12px' }}>
            1. The clock will be set at the server. The countdown timer in the top right corner of screen will display the remaining time available for you to complete the examination.
          </p>
          <p style={{ marginBottom: '14px' }}>
            2. The Question Palette displayed on the right side of screen will show the status of each question using one of the following symbols:
          </p>

          <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', marginBottom: '16px', background: '#f8fafc', padding: '12px', borderRadius: '6px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
              <div className="pal-badge state-not-visited">0</div>
              <span><strong>Not Visited:</strong> You have not visited the question yet.</span>
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
              <div className="pal-badge state-not-answered">0</div>
              <span><strong>Not Answered:</strong> You have not answered the question.</span>
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
              <div className="pal-badge state-answered">0</div>
              <span><strong>Answered:</strong> You have answered the question.</span>
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
              <div className="pal-badge state-marked">0</div>
              <span><strong>Marked for Review:</strong> You have NOT answered the question, but have marked it for review.</span>
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
              <div className="pal-badge state-ans-marked">0</div>
              <span><strong>Answered & Marked for Review:</strong> The question will be evaluated in the final calculation.</span>
            </div>
          </div>

          <h4 style={{ color: '#1a365d', marginBottom: '8px' }}>Marking Scheme</h4>
          <ul style={{ paddingLeft: '20px', marginBottom: '14px' }}>
            <li><strong>1-Mark MCQs:</strong> +1 for correct response, -0.33 for wrong response.</li>
            <li><strong>2-Mark MCQs:</strong> +2 for correct response, -0.66 for wrong response.</li>
            <li><strong>Numerical Answer Type (NAT) & MSQs:</strong> +1 or +2 for correct response, NO negative marking for wrong response.</li>
          </ul>

          <h4 style={{ color: '#1a365d', marginBottom: '8px' }}>Navigating to a Question</h4>
          <ul style={{ paddingLeft: '20px' }}>
            <li>Click on the question number in the Question Palette to go directly to that question.</li>
            <li>Click on <strong>Save & Next</strong> to save your answer and go to the next question.</li>
            <li>Click on <strong>Mark for Review & Next</strong> to save your answer for review.</li>
            <li>Click on <strong>Clear Response</strong> to deselect your chosen answer.</li>
          </ul>
        </div>

        <div className="cbt-modal-footer">
          <button className="pal-submit-btn" style={{ padding: '8px 24px' }} onClick={onClose}>
            Understood / Close
          </button>
        </div>
      </div>
    </div>
  );
}
