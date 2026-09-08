import React, { useState } from 'react';
import { X, Printer, Eye, EyeOff } from 'lucide-react';

export default function QuestionPaperModal({ isOpen, onClose, questions }) {
  if (!isOpen) return null;

  const [showKeys, setShowKeys] = useState(false);

  const handlePrint = () => {
    window.print();
  };

  return (
    <div className="cbt-modal-backdrop">
      <div className="cbt-modal-card" style={{ maxWidth: '850px', maxHeight: '90vh' }}>
        <div className="cbt-modal-header">
          <div>Question Paper View ({questions.length} Questions)</div>
          <button className="cbt-modal-close" onClick={onClose}><X size={20} /></button>
        </div>
        
        <div className="cbt-modal-body">
          {questions.map((q, idx) => (
            <div 
              key={q.id || idx} 
              style={{ 
                borderBottom: '1px solid #e2e8f0', 
                paddingBottom: '16px', 
                marginBottom: '16px' 
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px' }}>
                <span style={{ fontWeight: 800, color: '#1a365d' }}>
                  Q.{idx + 1} | GATE {q.year} (Q.{q.qn})
                </span>
                <span style={{ fontSize: '12px', color: '#718096', fontWeight: 600 }}>
                  {q.type} | {q.marks} Mark{q.marks > 1 ? 's' : ''} | {q.subject}
                </span>
              </div>
              
              <div style={{ fontSize: '14px', marginBottom: '10px', whiteSpace: 'pre-line' }}>
                {q.text}
              </div>

              {q.image && (
                <div style={{ margin: '8px 0', textAlign: 'center' }}>
                  <img 
                    src={q.image} 
                    alt={`Diagram for Q.${idx + 1}`} 
                    style={{ maxWidth: '100%', maxHeight: '220px', border: '1px solid #cbd5e0', borderRadius: '4px' }}
                  />
                </div>
              )}

              {q.options && q.options.length > 0 && (
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '6px', fontSize: '13px' }}>
                  {q.options.map(opt => (
                    <div key={opt.key} style={{ padding: '4px 8px', background: '#f8fafc', borderRadius: '4px', border: '1px solid #e2e8f0' }}>
                      <strong>({opt.key})</strong> {opt.text}
                    </div>
                  ))}
                </div>
              )}

              {showKeys && (
                <div style={{ marginTop: '8px', padding: '6px 10px', background: '#f0fff4', borderLeft: '3px solid #38a169', fontSize: '12.5px', color: '#22543d' }}>
                  <strong>Official Key:</strong> {q.answer}
                </div>
              )}
            </div>
          ))}
        </div>

        <div className="cbt-modal-footer" style={{ justifyContent: 'space-between' }}>
          <div style={{ display: 'flex', gap: '8px' }}>
            <button 
              type="button" 
              className="pal-util-btn" 
              onClick={() => setShowKeys(prev => !prev)}
              style={{ display: 'flex', alignItems: 'center', gap: '4px' }}
            >
              {showKeys ? <EyeOff size={14} /> : <Eye size={14} />}
              <span>{showKeys ? 'Hide Answer Keys' : 'Reveal Answer Keys'}</span>
            </button>

            <button 
              type="button" 
              className="pal-util-btn" 
              onClick={handlePrint}
              style={{ display: 'flex', alignItems: 'center', gap: '4px' }}
            >
              <Printer size={14} />
              <span>Print / Save PDF</span>
            </button>
          </div>

          <button className="pal-util-btn" style={{ padding: '8px 20px', fontWeight: 700 }} onClick={onClose}>
            Close Question Paper
          </button>
        </div>
      </div>
    </div>
  );
}
