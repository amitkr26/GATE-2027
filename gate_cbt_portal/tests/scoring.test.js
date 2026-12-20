import test from 'node:test';
import assert from 'node:assert/strict';
import { gradeQuestion, gradePaper } from '../src/scoring.js';

const q = (type, marks, answer) => ({ id: type + marks + answer, type, marks, answer });

test('one and two-mark MCQ: exact one-third negative penalty', () => {
  assert.deepEqual(gradeQuestion(q('MCQ', 1, 'B'), 'A').scoreAwarded, -1/3);
  assert.deepEqual(gradeQuestion(q('MCQ', 2, 'A'), 'D').scoreAwarded, -2/3);
  assert.equal(gradeQuestion(q('MCQ', 2, 'A'), 'A').scoreAwarded, 2);
  assert.equal(gradeQuestion(q('MCQ', 1, 'D OR A'), 'A').scoreAwarded, 1);
});

test('MSQ: exact set, any order, alternative keys, no partial or negative marks', () => {
  const two = q('MSQ', 2, 'A,C,D');
  assert.equal(gradeQuestion(two, ['D','A','C']).scoreAwarded, 2);
  assert.equal(gradeQuestion(two, ['A','C']).scoreAwarded, 0);
  assert.equal(gradeQuestion(two, ['A','C','C']).scoreAwarded, 0);
  const alt = q('MSQ', 2, 'A,D OR A,C,D');
  assert.equal(gradeQuestion(alt, ['D','A']).scoreAwarded, 2);
  assert.equal(gradeQuestion(alt, ['A','C','D']).scoreAwarded, 2);
  assert.equal(gradeQuestion(q('MSQ', 1, 'B'), ['B']).scoreAwarded, 1);
});

test('NAT: inclusive accepted interval, negative numbers, malformed inputs and no penalty', () => {
  assert.equal(gradeQuestion(q('NAT', 2, '1.5 to 2.5'), '2.5').scoreAwarded, 2);
  assert.equal(gradeQuestion(q('NAT', 2, '-3 to -1'), '-2').scoreAwarded, 2);
  assert.equal(gradeQuestion(q('NAT', 2, '2'), '2xyz').scoreAwarded, 0);
  assert.equal(gradeQuestion(q('NAT', 1, '2'), '2.1').scoreAwarded, 0);
});

test('Marks-to-All awards marks even when unanswered, but excludes them from accuracy', () => {
  const qs = [q('MCQ', 1, 'B'), q('MSQ', 2, 'A,C'), q('NAT', 2, '10'), q('MCQ', 2, 'MTA')];
  const result = gradePaper(qs, {0:'B',1:['A'],2:'10'}, {});
  assert.equal(result.maxMarks, 7);
  assert.equal(result.totalMarks, 5);
  assert.equal(result.correctCount, 2);
  assert.equal(result.wrongCount, 1);
  assert.equal(result.mtaCount, 1);
  assert.equal(result.unattemptedCount, 0);
  assert.equal(result.accuracy, 67);
  assert.equal(result.negMarksTotal, 0);
});
test('blank/zero-answer distinctions and standalone MTA', () => {
  const blank = gradePaper([q('MCQ',1,'A'),q('NAT',1,'0'),q('MCQ',2,'Marks to All')], {1:'0'});
  assert.equal(blank.unattemptedCount, 1);
  assert.equal(blank.totalMarks, 3);
  assert.equal(blank.accuracy, 100);
});
