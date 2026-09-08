import React from 'react';
import { Delete } from 'lucide-react';

export default function NatKeypad({ value, onChange }) {
  const handleKeyClick = (key) => {
    let curr = value ? String(value) : '';
    if (key === 'clear') {
      onChange('');
    } else if (key === 'backspace') {
      onChange(curr.slice(0, -1));
    } else if (key === '-') {
      if (curr.startsWith('-')) {
        onChange(curr.slice(1));
      } else {
        onChange('-' + curr);
      }
    } else if (key === '.') {
      if (!curr.includes('.')) {
        onChange(curr === '' ? '0.' : curr + '.');
      }
    } else {
      onChange(curr + key);
    }
  };

  return (
    <div className="cbt-nat-container">
      <div style={{ fontSize: '12px', fontWeight: 700, color: '#4a5568' }}>
        TCS iON Virtual Numeric Keypad (Use mouse or keyboard):
      </div>

      <input 
        type="text" 
        className="cbt-nat-display"
        placeholder="Enter numerical answer"
        value={value || ''}
        onChange={(e) => onChange(e.target.value)}
      />

      <div className="cbt-nat-grid">
        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('7')}>7</button>
        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('8')}>8</button>
        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('9')}>9</button>

        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('4')}>4</button>
        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('5')}>5</button>
        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('6')}>6</button>

        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('1')}>1</button>
        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('2')}>2</button>
        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('3')}>3</button>

        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('0')}>0</button>
        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('.')}>.</button>
        <button type="button" className="cbt-nat-btn" onClick={() => handleKeyClick('-')}>−</button>

        <button 
          type="button" 
          className="cbt-nat-btn btn-action" 
          style={{ gridColumn: 'span 2' }}
          onClick={() => handleKeyClick('backspace')}
        >
          <span style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '4px' }}>
            <Delete size={14} /> Backspace
          </span>
        </button>
        <button 
          type="button" 
          className="cbt-nat-btn btn-action" 
          onClick={() => handleKeyClick('clear')}
        >
          Clear
        </button>
      </div>
    </div>
  );
}
