import { isPlaceholderQuestion } from './contentQuality.js';
export const numeric = value => {
  const s = String(value ?? '').trim().replace(/[‐–—−]/g, '-');
  return /^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?$/i.test(s) && Number.isFinite(Number(s)) ? Number(s) : NaN;
};
export const keys = value => String(value ?? '').trim().toUpperCase().split(/\s*(?:[,;]|\bOR\b)\s*|\s+/).filter(Boolean);
export const isMTA = value => /^(MTA|marks to all)$/i.test(String(value ?? '').trim());
export function natMatches(value, answer) {
  const n = numeric(value);
  return Number.isFinite(n) && String(answer).split(';').some(part => {
    const bounds = part.trim().split(/\s*(?:\bto\b|:)\s*/i).map(numeric);
    return bounds.every(Number.isFinite) && (bounds.length === 1 ? n === bounds[0] : bounds.length === 2 && n >= Math.min(...bounds) && n <= Math.max(...bounds));
  });
}
const subjects = {'Engineering_Mathematics':'Engineering Mathematics','Network_Theory':'Network Theory','General_Aptitude':'General Aptitude','Analog_Circuits':'Analog Circuits','Digital_Circuits':'Digital Circuits','Signals_and_Systems':'Signals and Systems','Control_Systems':'Control Systems','Electronic_Devices':'Electronic Devices (EDC)'};
export function partitionQuestions(rows) {
  const active = [], quarantine = [], seen = new Set();
  for (const raw of rows) {
    const q = {...raw, subject: subjects[raw.subject] || raw.subject};
    const reasons = [];
    if (!q.id || seen.has(q.id)) reasons.push('missing or duplicate ID');
    seen.add(q.id);
    if (q.year === 2009 && q.qn > 60) reasons.push('phantom 2009 record');
    if (q.year === 2017 && q.session === 'S1') reasons.push('2017 S1 source/visual verification pending');
    if (![1,2].includes(q.marks) || !['MCQ','MSQ','NAT'].includes(q.type)) reasons.push('invalid marks/type');
    if (!isMTA(q.answer)) {
      if (q.type === 'NAT') {
        if (!String(q.answer ?? '').split(';').every(p => {const b=p.trim().split(/\s*(?:\bto\b|:)\s*/i);return b.length<=2 && b.every(x=>Number.isFinite(numeric(x)));})) reasons.push('invalid NAT key');
      } else if (!keys(q.answer).length || !keys(q.answer).every(k => /^[A-D]$/.test(k))) reasons.push('unresolved option key');
    }
    if (!String(q.text ?? '').trim()) reasons.push('missing question text');
    if (isPlaceholderQuestion(q.text) && !String(q.image ?? '').trim()) reasons.push('placeholder question without a source image');
    if (q.type !== 'NAT') {
      const options = q.options;
      if (!Array.isArray(options) || options.length !== 4 ||
          new Set(options.map(o => String(o?.key ?? '').toUpperCase())).size !== 4 ||
          options.some(o => !/^[A-D]$/i.test(String(o?.key ?? '')) ||
            !String(o?.text ?? '').trim() ||
            /^(?:Option\s*\(?[A-D]\)?|\(?[A-D]\)?)$/i.test(String(o.text).trim()))) {
        reasons.push('options require source verification');
      }
    }
    if (reasons.length) quarantine.push({id:q.id,reasons}); else active.push(q);
  }
  return {active,quarantine};
}
export function shuffle(rows, random = Math.random) {
  const a = [...rows];
  for(let i=a.length-1;i>0;i--){const j=Math.floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}
  return a;
}
export function fullMock(rows, random = Math.random) {
  const pool = shuffle(rows,random), result=[];
  const take=(predicate,marks,count)=>{const chosen=pool.filter(q=>predicate(q)&&q.marks===marks&&!result.includes(q)).slice(0,count);if(chosen.length!==count)return false;result.push(...chosen);return true;};
  const ga=q=>q.subject==='General Aptitude', math=q=>q.subject==='Engineering Mathematics', core=q=>!ga(q)&&!math(q);
  if(!take(ga,1,5)||!take(ga,2,5))return null;
  for(let n=1;n<=13;n+=2){
    result.splice(10);
    const two=(13-n)/2;
    if(take(math,1,n)&&take(math,2,two)&&take(core,1,25-n)&&take(core,2,30-two))return result;
  }
  return null;
}
