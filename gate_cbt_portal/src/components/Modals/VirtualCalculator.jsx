import React, { useState, useRef, useEffect } from 'react';
import { X } from 'lucide-react';
import '../../styles/calculator.css';

export default function VirtualCalculator({ isOpen, onClose }) {
  const [display, setDisplay] = useState('0');
  const [subDisplay, setSubDisplay] = useState('');
  const [angleMode, setAngleMode] = useState('deg'); // 'deg' or 'rad'
  const [memory, setMemory] = useState(0);
  const [pos, setPos] = useState({ x: typeof window !== 'undefined' ? window.innerWidth - 520 : 100, y: 70 });
  const isDragging = useRef(false);
  const dragStart = useRef({ x: 0, y: 0 });

  const handleMouseDown = (e) => {
    isDragging.current = true;
    dragStart.current = { x: e.clientX - pos.x, y: e.clientY - pos.y };
  };

  useEffect(() => {
    if (!isOpen) return;
    const handleMouseMove = (e) => {
      if (!isDragging.current) return;
      setPos({
        x: Math.max(10, Math.min(window.innerWidth - 500, e.clientX - dragStart.current.x)),
        y: Math.max(10, Math.min(window.innerHeight - 360, e.clientY - dragStart.current.y))
      });
    };
    const handleMouseUp = () => {
      isDragging.current = false;
    };
    window.addEventListener('mousemove', handleMouseMove);
    window.addEventListener('mouseup', handleMouseUp);
    return () => {
      window.removeEventListener('mousemove', handleMouseMove);
      window.removeEventListener('mouseup', handleMouseUp);
    };
  }, [isOpen, pos]);

  if (!isOpen) return null;

  const handleNum = (n) => {
    if (display === '0' || display === 'Error') {
      setDisplay(String(n));
    } else {
      setDisplay(display + n);
    }
  };

  const handleDecimal = () => {
    if (!display.includes('.')) {
      setDisplay(display + '.');
    }
  };

  const handleClear = () => {
    setDisplay('0');
    setSubDisplay('');
  };

  const handleBackspace = () => {
    if (display.length > 1) {
      setDisplay(display.slice(0, -1));
    } else {
      setDisplay('0');
    }
  };

  const handleOp = (op) => {
    setSubDisplay(display + ' ' + op);
    setDisplay('0');
  };

  const toAngle = (val) => {
    return angleMode === 'deg' ? (val * Math.PI) / 180 : val;
  };

  const fromAngle = (val) => {
    return angleMode === 'deg' ? (val * 180) / Math.PI : val;
  };

  const handleMathFunc = (fn) => {
    const v = parseFloat(display);
    if (isNaN(v)) return;
    try {
      let res = 0;
      switch (fn) {
        case 'sin': res = Math.sin(toAngle(v)); break;
        case 'cos': res = Math.cos(toAngle(v)); break;
        case 'tan': res = Math.tan(toAngle(v)); break;
        case 'asin': res = fromAngle(Math.asin(v)); break;
        case 'acos': res = fromAngle(Math.acos(v)); break;
        case 'atan': res = fromAngle(Math.atan(v)); break;
        case 'sinh': res = Math.sinh(v); break;
        case 'cosh': res = Math.cosh(v); break;
        case 'tanh': res = Math.tanh(v); break;
        case 'ln': res = Math.log(v); break;
        case 'log': res = Math.log10(v); break;
        case 'exp': res = Math.exp(v); break;
        case '10^x': res = Math.pow(10, v); break;
        case 'sqrt': res = Math.sqrt(v); break;
        case 'cbrt': res = Math.cbrt(v); break;
        case 'sqr': res = v * v; break;
        case 'cube': res = v * v * v; break;
        case 'inv': res = 1 / v; break;
        case 'fact':
          if (v < 0 || !Number.isInteger(v)) { res = NaN; }
          else {
            let f = 1;
            for (let i = 2; i <= v; i++) f *= i;
            res = f;
          }
          break;
        case 'plusminus': res = -v; break;
        default: break;
      }
      if (isNaN(res) || !isFinite(res)) {
        setDisplay('Error');
      } else {
        setDisplay(String(Number(res.toFixed(10))));
      }
    } catch {
      setDisplay('Error');
    }
  };

  const handleConstant = (c) => {
    if (c === 'pi') setDisplay(String(Math.PI));
    if (c === 'e') setDisplay(String(Math.E));
  };

  const handleEqual = () => {
    if (!subDisplay) return;
    const parts = subDisplay.trim().split(' ');
    if (parts.length < 2) return;
    const a = parseFloat(parts[0]);
    const op = parts[1];
    const b = parseFloat(display);
    let res = 0;
    switch (op) {
      case '+': res = a + b; break;
      case '-': res = a - b; break;
      case '*': res = a * b; break;
      case '/': res = b !== 0 ? a / b : NaN; break;
      case 'mod': res = a % b; break;
      case 'x^y': res = Math.pow(a, b); break;
      default: break;
    }
    setSubDisplay(subDisplay + ' ' + display + ' =');
    setDisplay(isNaN(res) || !isFinite(res) ? 'Error' : String(Number(res.toFixed(10))));
  };

  // Memory keys
  const handleMem = (type) => {
    const v = parseFloat(display) || 0;
    if (type === 'MC') setMemory(0);
    if (type === 'MR') setDisplay(String(memory));
    if (type === 'MS') setMemory(v);
    if (type === 'M+') setMemory(memory + v);
    if (type === 'M-') setMemory(memory - v);
  };

  return (
    <div 
      className="calc-modal-wrapper"
      style={{ left: `${pos.x}px`, top: `${pos.y}px` }}
    >
      <div className="calc-header" onMouseDown={handleMouseDown}>
        <div className="calc-title">GATE Scientific Calculator</div>
        <button className="calc-close-btn" onClick={onClose}>
          <X size={14} />
        </button>
      </div>

      <div className="calc-body">
        <div className="calc-display-wrap">
          <div className="calc-sub-display">{subDisplay}</div>
          <div className="calc-main-display">{display}</div>
        </div>

        <div className="calc-controls-row">
          <div className="calc-radio-group">
            <label>
              <input 
                type="radio" 
                name="angle" 
                checked={angleMode === 'deg'} 
                onChange={() => setAngleMode('deg')} 
              /> Deg
            </label>
            <label>
              <input 
                type="radio" 
                name="angle" 
                checked={angleMode === 'rad'} 
                onChange={() => setAngleMode('rad')} 
              /> Rad
            </label>
          </div>
          <div style={{ fontSize: '11px', color: '#718096', fontWeight: 600 }}>
            TCS iON Standard
          </div>
        </div>

        <div className="calc-grid">
          {/* Row 1: Memory */}
          <button className="calc-key fn-key" onClick={() => handleMem('MC')}>MC</button>
          <button className="calc-key fn-key" onClick={() => handleMem('MR')}>MR</button>
          <button className="calc-key fn-key" onClick={() => handleMem('MS')}>MS</button>
          <button className="calc-key fn-key" onClick={() => handleMem('M+')}>M+</button>
          <button className="calc-key fn-key" onClick={() => handleMem('M-')}>M-</button>
          <button className="calc-key clear-key" onClick={handleBackspace}>Bksp</button>

          {/* Row 2: Trig */}
          <button className="calc-key fn-key" onClick={() => handleMathFunc('sin')}>sin</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('cos')}>cos</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('tan')}>tan</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('ln')}>ln</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('log')}>log</button>
          <button className="calc-key clear-key" onClick={handleClear}>C</button>

          {/* Row 3: Inverse Trig & Powers */}
          <button className="calc-key fn-key" onClick={() => handleMathFunc('asin')}>asin</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('acos')}>acos</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('atan')}>atan</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('exp')}>eˣ</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('10^x')}>10ˣ</button>
          <button className="calc-key op-key" onClick={() => handleOp('/')}>÷</button>

          {/* Row 4: Hyperbolic & Roots */}
          <button className="calc-key fn-key" onClick={() => handleMathFunc('sinh')}>sinh</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('cosh')}>cosh</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('tanh')}>tanh</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('sqrt')}>√</button>
          <button className="calc-key fn-key" onClick={() => handleOp('x^y')}>xʸ</button>
          <button className="calc-key op-key" onClick={() => handleOp('*')}>×</button>

          {/* Row 5: 7 8 9 - */}
          <button className="calc-key fn-key" onClick={() => handleMathFunc('sqr')}>x²</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('cube')}>x³</button>
          <button className="calc-key num-key" onClick={() => handleNum(7)}>7</button>
          <button className="calc-key num-key" onClick={() => handleNum(8)}>8</button>
          <button className="calc-key num-key" onClick={() => handleNum(9)}>9</button>
          <button className="calc-key op-key" onClick={() => handleOp('-')}>−</button>

          {/* Row 6: 4 5 6 + */}
          <button className="calc-key fn-key" onClick={() => handleMathFunc('inv')}>1/x</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('fact')}>n!</button>
          <button className="calc-key num-key" onClick={() => handleNum(4)}>4</button>
          <button className="calc-key num-key" onClick={() => handleNum(5)}>5</button>
          <button className="calc-key num-key" onClick={() => handleNum(6)}>6</button>
          <button className="calc-key op-key" onClick={() => handleOp('+')}>+</button>

          {/* Row 7: 1 2 3 = */}
          <button className="calc-key fn-key" onClick={() => handleConstant('pi')}>π</button>
          <button className="calc-key fn-key" onClick={() => handleConstant('e')}>e</button>
          <button className="calc-key num-key" onClick={() => handleNum(1)}>1</button>
          <button className="calc-key num-key" onClick={() => handleNum(2)}>2</button>
          <button className="calc-key num-key" onClick={() => handleNum(3)}>3</button>
          <button className="calc-key op-key" onClick={() => handleOp('mod')}>mod</button>

          {/* Row 8: 0 . +/- = */}
          <button className="calc-key fn-key" onClick={() => handleMathFunc('plusminus')}>±</button>
          <button className="calc-key fn-key" onClick={() => handleMathFunc('cbrt')}>∛</button>
          <button className="calc-key num-key" onClick={() => handleNum(0)}>0</button>
          <button className="calc-key num-key" onClick={handleDecimal}>.</button>
          <button 
            className="calc-key equal-key" 
            style={{ gridColumn: 'span 2' }} 
            onClick={handleEqual}
          >
            =
          </button>
        </div>
      </div>
    </div>
  );
}
