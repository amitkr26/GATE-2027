// Test the exact scoring logic from ResultDashboard.jsx
const testCases = [
  { id: 'TC01', q: { type: 'MCQ', marks: 1, answer: 'B' }, u: 'B', expectedScore: 1.0, expectedAttempted: true, expectedCorrect: true },
  { id: 'TC02', q: { type: 'MCQ', marks: 1, answer: 'B' }, u: 'C', expectedScore: -0.33, expectedAttempted: true, expectedCorrect: false },
  { id: 'TC03', q: { type: 'MCQ', marks: 2, answer: 'A' }, u: 'A', expectedScore: 2.0, expectedAttempted: true, expectedCorrect: true },
  { id: 'TC04', q: { type: 'MCQ', marks: 2, answer: 'A' }, u: 'D', expectedScore: -0.66, expectedAttempted: true, expectedCorrect: false },
  { id: 'TC05', q: { type: 'MSQ', marks: 1, answer: 'A,B' }, u: ['A', 'B'], expectedScore: 1.0, expectedAttempted: true, expectedCorrect: true },
  { id: 'TC06', q: { type: 'MSQ', marks: 2, answer: 'A,B' }, u: ['A'], expectedScore: 0.0, expectedAttempted: true, expectedCorrect: false },
  { id: 'TC07', q: { type: 'MSQ', marks: 2, answer: 'A,B' }, u: ['A', 'C'], expectedScore: 0.0, expectedAttempted: true, expectedCorrect: false },
  { id: 'TC08', q: { type: 'NAT', marks: 1, answer: '10' }, u: '10', expectedScore: 1.0, expectedAttempted: true, expectedCorrect: true },
  { id: 'TC09', q: { type: 'NAT', marks: 2, answer: '5 to 7' }, u: '6.2', expectedScore: 2.0, expectedAttempted: true, expectedCorrect: true },
  { id: 'TC10', q: { type: 'NAT', marks: 2, answer: '10:15' }, u: '12', expectedScore: 2.0, expectedAttempted: true, expectedCorrect: true },
  { id: 'TC11', q: { type: 'NAT', marks: 2, answer: '2 to 4; 6 to 8' }, u: '7', expectedScore: 2.0, expectedAttempted: true, expectedCorrect: true },
  { id: 'TC12', q: { type: 'NAT', marks: 2, answer: '5 to 7' }, u: '9', expectedScore: 0.0, expectedAttempted: true, expectedCorrect: false },
  { id: 'TC13', q: { type: 'NAT', marks: 2, answer: '5 to 7' }, u: '', expectedScore: 0.0, expectedAttempted: false, expectedCorrect: false },
  { id: 'TC14', q: { type: 'MCQ', marks: 2, answer: 'MTA' }, u: 'A', expectedScore: 2.0, expectedAttempted: true, expectedCorrect: true },
  { id: 'TC15', q: { type: 'MCQ', marks: 2, answer: 'MTA' }, u: '', expectedScore: 2.0, expectedAttempted: false, expectedCorrect: true },
  { id: 'TC16', q: { type: 'MCQ', marks: 2, answer: 'C ; D' }, u: 'C', expectedScore: 2.0, expectedAttempted: true, expectedCorrect: true },
  { id: 'TC17', q: { type: 'MSQ', marks: 2, answer: 'A,B' }, u: [], expectedScore: 0.0, expectedAttempted: false, expectedCorrect: false },
];

function evaluate(q, uAns) {
  const marks = q.marks || 1;
  let isAttempted = false;
  let isCorrect = false;
  let scoreAwarded = 0;
  let penalty = 0;

  const cleanA = String(q.answer || '').replace(/[‐–—−]/g, '-').trim();
  const isMTA = cleanA.toUpperCase() === 'MTA' || cleanA.toLowerCase().includes('marks to all');
  const hasAnswer = uAns !== undefined && uAns !== null && uAns !== '' && (!Array.isArray(uAns) || uAns.length > 0);

  if (isMTA) {
    // Official GATE Rule: Marks to All awards full marks to all candidates
    isAttempted = hasAnswer;
    isCorrect = true;
    scoreAwarded = marks;
  } else if (hasAnswer) {
    isAttempted = true;

    if (q.type === 'MCQ') {
      const cleanU = String(uAns).trim().toUpperCase();
      const acceptableKeys = cleanA.split(/[\s,;]+|\bor\b/i).map(x => x.trim().toUpperCase()).filter(Boolean);
      if (cleanU === cleanA.toUpperCase() || acceptableKeys.includes(cleanU)) {
        isCorrect = true;
        scoreAwarded = marks;
      } else {
        isCorrect = false;
        penalty = marks === 1 ? 0.33 : 0.66;
        scoreAwarded = -penalty;
      }
    } else if (q.type === 'MSQ') {
      const uList = Array.isArray(uAns) ? uAns.map(x => String(x).trim().toUpperCase()).sort() : [];
      const aList = cleanA.split(/[,; ]+/).map(x => x.trim().toUpperCase()).sort();
      if (uList.length > 0 && uList.join('') === aList.join('')) {
        isCorrect = true;
        scoreAwarded = marks;
      } else {
        isCorrect = false;
        scoreAwarded = 0;
      }
    } else if (q.type === 'NAT') {
      const cleanU = String(uAns).replace(/[‐–—−]/g, '-').trim();
      const uNum = parseFloat(cleanU);
      
      let matched = false;
      if (!isNaN(uNum)) {
        const subRanges = cleanA.split(';').map(s => s.trim()).filter(Boolean);
        for (const sub of subRanges) {
          if (sub.includes('to') || sub.includes(':')) {
            const delimiter = sub.includes('to') ? 'to' : ':';
            const [low, high] = sub.split(delimiter).map(x => parseFloat(x.trim()));
            if (!isNaN(low) && !isNaN(high)) {
              const minVal = Math.min(low, high);
              const maxVal = Math.max(low, high);
              if (uNum >= minVal - 0.001 && uNum <= maxVal + 0.001) {
                matched = true;
                break;
              }
            }
          } else {
            const exactA = parseFloat(sub);
            if (!isNaN(exactA) && Math.abs(uNum - exactA) < 0.05) {
              matched = true;
              break;
            }
          }
        }
      }

      if (matched) {
        isCorrect = true;
        scoreAwarded = marks;
      } else {
        isCorrect = false;
        scoreAwarded = 0;
      }
    }
  } else {
    isAttempted = false;
  }

  return { isAttempted, isCorrect, scoreAwarded };
}

let passCount = 0;
let failCount = 0;

console.log('================================================================================');
console.log(' PHASE 5 JAVASCRIPT DETERMINISTIC SCORING VALIDATION');
console.log('================================================================================');

testCases.forEach(tc => {
  const res = evaluate(tc.q, tc.u);
  const scoreDiff = Math.abs(res.scoreAwarded - tc.expectedScore);
  const scoreMatches = scoreDiff < 0.001;
  const attemptedMatches = res.isAttempted === tc.expectedAttempted;
  const correctMatches = res.isCorrect === tc.expectedCorrect;

  if (scoreMatches && attemptedMatches && correctMatches) {
    passCount++;
    console.log(`[PASS] ${tc.id}: Expected=${tc.expectedScore.toFixed(2)}, Actual=${res.scoreAwarded.toFixed(2)} | Att: ${res.isAttempted} | Corr: ${res.isCorrect}`);
  } else {
    failCount++;
    console.log(`[FAIL] ${tc.id}: Expected=${tc.expectedScore.toFixed(2)}, Actual=${res.scoreAwarded.toFixed(2)} | Att: ${res.isAttempted} (exp ${tc.expectedAttempted}) | Corr: ${res.isCorrect} (exp ${tc.expectedCorrect})`);
  }
});

console.log('--------------------------------------------------------------------------------');
console.log(`TOTAL: ${testCases.length} | PASS: ${passCount} | FAIL: ${failCount}`);
if (failCount > 0) {
  process.exit(1);
}
