import { readFileSync } from 'node:fs';
import { partitionQuestions } from '../src/examIntegrity.js';

const json = JSON.parse(readFileSync(new URL('../src/data/questions.json', import.meta.url), 'utf8'));
const { active, quarantine } = partitionQuestions(json);
const valid = new Set(active.map(q => q.id));
const years = Array.from({length:20},(_,i)=>2007+i);
const rows = [];
for (const year of years) {
  const source = json.filter(q => q.year === year);
  const sessions = [...new Set(source.map(q=>q.session || 'single'))].sort();
  for(const session of sessions) {
    const all = source.filter(q=>(q.session || 'single')===session);
    const playable = all.filter(q=>valid.has(q.id));
    rows.push({
      year,
      session,
      indexed: all.length,
      playable: playable.length,
      playableMarks: playable.reduce((s,q)=>s+q.marks,0),
      fullPaper: playable.length===65 && playable.reduce((s,q)=>s+q.marks,0)===100
    });
  }
}
const issueCounts={};
for(const q of quarantine)for(const reason of q.reasons)issueCounts[reason]=(issueCounts[reason]||0)+1;
console.log('GATE EC source readiness audit — structural validation, not official verification');
console.table(rows);
console.log('Indexed:',json.length,'Playable:',active.length,'Quarantined:',quarantine.length);
console.table(Object.entries(issueCounts).map(([reason,count])=>({reason,count})).sort((a,b)=>b.count-a.count));
if (years.some(y=>!json.some(q=>q.year===y))) {
  console.error('FAIL: a year 2007–2026 is missing from the index');
  process.exitCode=1;
}
if (active.length + quarantine.length !== json.length) {
  console.error('FAIL: partition lost or duplicated records');
  process.exitCode=1;
}
