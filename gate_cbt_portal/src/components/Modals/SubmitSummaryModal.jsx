import React from 'react';
import { X, AlertCircle } from 'lucide-react';

export default function SubmitSummaryModal({ isOpen, onClose, onConfirm, summary, _isStudyMode }) {
  if (!isOpen) return null;

  return (
    <div className="cbt-modal-backdrop">
      <div className="cbt-modal-card" style={{ maxWidth: '600px' }}>
        <div className="cbt-modal-header" style={{ background: '#2b6cb0' }}>
          <div>Exam Summary & Final Submission</div>
          <button className="cbt-modal-close" onClick={onClose}><X size={20} /></button>
        </div>

        <div className="cbt-modal-body">
          <div style={{ display: 'flex', alignItems: 'center', gap: '10px', background: '#ebf8ff', padding: '12px', borderRadius: '6px', marginBottom: '16px', border: '1px solid #bee3f8' }}>
            <AlertCircle size={24} color="#2b6cb0" />
            <div style={{ fontSize: '13px', color: '#2b6cb0' }}>
              <strong>Pre-Submission Audit:</strong> Please review your attempt statistics below before submitting.
            </div>
          </div>

          <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '13px', marginBottom: '16px' }}>
            <thead>
              <tr style={{ background: '#edf2f7', textAlign: 'left' }}>
                <th style={{ padding: '8px 12px', border: '1px solid #cbd5e0' }}>Status / Category</th>
                <th style={{ padding: '8px 12px', border: '1px solid #cbd5e0', textAlign: 'center' }}>No. of Questions</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0' }}>Total Questions</td>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0', textAlign: 'center', fontWeight: 700 }}>
                  {summary.total}
                </td>
              </tr>
              <tr>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0', color: '#276749' }}>
                  Answered (Green)
                </td>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0', textAlign: 'center', fontWeight: 700, color: '#276749' }}>
                  {summary.answered}
                </td>
              </tr>
              <tr>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0', color: '#9b2c2c' }}>
                  Not Answered (Red)
                </td>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0', textAlign: 'center', fontWeight: 700, color: '#9b2c2c' }}>
                  {summary.notAnswered}
                </td>
              </tr>
              <tr>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0', color: '#6b46c1' }}>
                  Marked for Review (Purple)
                </td>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0', textAlign: 'center', fontWeight: 700, color: '#6b46c1' }}>
                  {summary.marked}
                </td>
              </tr>
              <tr>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0', color: '#6b46c1' }}>
                  Answered & Marked for Review (Evaluated)
                </td>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0', textAlign: 'center', fontWeight: 700, color: '#6b46c1' }}>
                  {summary.answeredAndMarked}
                </td>
              </tr>
              <tr>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0', color: '#718096' }}>
                  Not Visited (Gray)
                </td>
                <td style={{ padding: '8px 12px', border: '1px solid #cbd5e0', textAlign: 'center', fontWeight: 700, color: '#718096' }}>
                  {summary.notVisited}
                </td>
              </tr>
            </tbody>
          </table>

          <div style={{ fontSize: '13px', color: '#718096' }}>
            Are you sure you want to end this practice session? Once submitted, your scorecard, analytics, and comprehensive analytical derivations will be generated immediately.
          </div>
        </div>

        <div className="cbt-modal-footer">
          <button 
            className="pal-util-btn" 
            style={{ padding: '8px 18px', fontWeight: 700 }}
            onClick={onClose}
          >
            Cancel & Return to Exam
          </button>
          <button 
            className="btn-action-cbt btn-save-next" 
            style={{ padding: '8px 24px' }}
            onClick={onConfirm}
          >
            Yes, Submit & View Results
          </button>
        </div>
      </div>
    </div>
  );
}
