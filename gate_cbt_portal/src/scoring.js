import { natMatches, isMTA } from './examIntegrity.js';

const attempted = value => value !== undefined && value !== null && String(value).trim() !== '' && (!Array.isArray(value) || value.length > 0);
const normalize = value => String(value ?? '').trim().toUpperCase();

function singleKeys(raw) {
  return normalize(raw).split(/\s*(?:[,;]|\bOR\b)\s*/).filter(Boolean);
}

function canonicalSet(value) {
  const arr = Array.isArray(value) ? value : normalize(value).split(/[,;\s]+/);
  const keys = arr.map(normalize);
  return keys.every(k => /^[A-D]$/.test(k)) && new Set(keys).size === keys.length
    ? keys.sort().join('') : null;
}

/**
 * Evaluate a single question using the GATE mark scheme:
 * MCQ - marks/3 penalty; MSQ and NAT - no negative marking; MTA - full marks.
 * Accepted alternative MSQ sets must use ';' or ' OR ' (not a comma).
 */
export function gradeQuestion(q, userAnswer) {
  const marks = q.marks === 2 ? 2 : 1;
  const didAttempt = attempted(userAnswer);
  if (isMTA(q.answer)) {
    return { isAttempted: didAttempt, isCorrect: true, scoreAwarded: marks, negative: 0, isMTA: true };
  }
  if (!didAttempt) {
    return { isAttempted: false, isCorrect: false, scoreAwarded: 0, negative: 0, isMTA: false };
  }
  let isCorrect = false;
  if (q.type === 'NAT') isCorrect = natMatches(userAnswer, q.answer);
  else if (q.type === 'MCQ') isCorrect = singleKeys(q.answer).includes(normalize(userAnswer));
  else if (q.type === 'MSQ') {
    const actual = canonicalSet(userAnswer);
    isCorrect = actual !== null && normalize(q.answer).split(/\s*(?:;|\bOR\b)\s*/).some(answer => canonicalSet(answer) === actual);
  }
  const negative = q.type === 'MCQ' && !isCorrect ? marks / 3 : 0;
  return { isAttempted: true, isCorrect, scoreAwarded: isCorrect ? marks : (negative ? -negative : 0), negative, isMTA: false };
}

export function gradePaper(questions, userAnswers = {}, questionStates = {}) {
  const items = questions.map((q, originalIndex) => {
    const userAnswer = userAnswers[originalIndex];
    return { ...q, originalIndex, userAnswer, state: questionStates[originalIndex], ...gradeQuestion(q, userAnswer) };
  });
  const regular = items.filter(q => !q.isMTA);
  const attemptedRegular = regular.filter(q => q.isAttempted);
  const correctCount = attemptedRegular.filter(q => q.isCorrect).length;
  const wrongCount = attemptedRegular.length - correctCount;
  const mtaCount = items.filter(q => q.isMTA).length;
  const totalMarks = items.reduce((s, q) => s + q.scoreAwarded, 0);
  const negMarksTotal = items.reduce((s, q) => s + q.negative, 0);
  const maxMarks = questions.reduce((s, q) => s + q.marks, 0);
  return {
    items,
    totalMarks: Number(totalMarks.toFixed(2)),
    maxMarks,
    correctCount,
    wrongCount,
    mtaCount,
    unattemptedCount: regular.length - attemptedRegular.length,
    negMarksTotal: Number(negMarksTotal.toFixed(2)),
    accuracy: attemptedRegular.length ? Math.round(correctCount / attemptedRegular.length * 100) : 0
  };
}
