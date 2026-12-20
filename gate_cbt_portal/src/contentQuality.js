/** Educational-content display policy. A source pointer is not proof of a worked solution. */
export function isPlaceholderQuestion(text) {
  const value = String(text ?? '').trim();
  return /^\[GATE\s+\d{4}/i.test(value) ||
    /^GATE\s+\d{4}\s+(?:Question|Q\.)\s*\d+\s*\(/i.test(value) ||
    /\(Official Scanned Paper\)|\(Scanned Original Paper\)|Standard GATE/i.test(value);
}
export function hasReliableWorkedSolution(solution) {
  const s = String(solution ?? '').trim();
  if (!s) return false;
  // These are generated generic explanations found in the current data export.
  if (/Core Concept Identified:|Governing Law \/ Formulation:|Apply standard circuit and electromagnetic network relations/i.test(s)) return false;
  if (/Core Principle:\*\* Standard analytical method|Question identity and solution verified against/i.test(s)) return false;
  if (/^\s*(?:Refer to|See)\s+(?:official|question|source)/i.test(s)) return false;
  return true;
}
export const answerKeyLabel = 'Supplied answer key (independent verification pending)';
