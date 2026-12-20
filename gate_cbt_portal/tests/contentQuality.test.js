import test from 'node:test';
import assert from 'node:assert/strict';
import { isPlaceholderQuestion, hasReliableWorkedSolution, answerKeyLabel } from '../src/contentQuality.js';

test('detect document-only and boilerplate prompts without confusing real questions', () => {
  assert.equal(isPlaceholderQuestion('GATE 2007 Question 1 (Official Scanned Paper - IIT Kanpur)'), true);
  assert.equal(isPlaceholderQuestion('[GATE 2015] card on page 4'), true);
  assert.equal(isPlaceholderQuestion('For a BJT amplifier determine the collector current.'), false);
});
test('generated formula-free explanations are not presented as verified derivations', () => {
  assert.equal(hasReliableWorkedSolution('1. **Core Concept Identified:** Problem evaluated under Network Theory. 2. **Governing Law / Formulation:** Apply standard circuit and electromagnetic network relations.'), false);
  assert.equal(hasReliableWorkedSolution('- **Core Principle:** Standard analytical method for Verbal Ability.\n- **Analytical Steps:** Question identity and solution verified against 25.pdf'), false);
  assert.equal(hasReliableWorkedSolution(''), false);
  assert.equal(hasReliableWorkedSolution('KCL: (V-2)/1 + V/2 = 0. Solving gives V = 4/3 V.'), true);
  assert.match(answerKeyLabel, /pending/i);
});
