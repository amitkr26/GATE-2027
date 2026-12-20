import React, { useMemo, useState, useEffect } from 'react';
import { BookOpenCheck, CheckCircle2, Circle, Play, Clock, AlertCircle } from 'lucide-react';
import '../../styles/study-planner.css';

const SUBJECT_ORDER = [
  'General Aptitude', 'Engineering Mathematics', 'Network Theory',
  'Signals and Systems', 'Digital Circuits', 'Electronic Devices (EDC)',
  'Analog Circuits', 'Control Systems', 'Communications', 'Electromagnetics (EMT)'
];
const normalize = s => ({
  'Digital Electronics':'Digital Circuits',
  'Analog Electronics':'Analog Circuits',
  'Electronic Devices':'Electronic Devices (EDC)',
  'Communication':'Communications',
  'EMFT':'Electromagnetics (EMT)',
  'Electromagnetics':'Electromagnetics (EMT)'
}[s] || s);
const phases = [
  {name:'Foundation',start:0,end:0.25,focus:'Engineering Mathematics, General Aptitude, DC circuits, basic signals'},
  {name:'Core electronics',start:0.25,end:0.55,focus:'Electronic Devices, Analog, Digital, Signals and Networks'},
  {name:'Advanced subjects',start:0.55,end:0.8,focus:'Communication, Control Systems, Electromagnetics, mixed PYQs'},
  {name:'Revision and mocks',start:0.8,end:1,focus:'Timed CBTs, incorrect-question log, formula revision and reattempts'}
];
const loadProgress = () => {
  try {
    const p = JSON.parse(localStorage.getItem('gate_ec_study_topics_v1'));
    return Array.isArray(p) ? p.filter(x => typeof x === 'string') : [];
  } catch {return [];}
};
const idFor = (s,t) => s + '\u0001' + t;
export default function StudyPlanner({ questions, onStartTest }) {
  const [days,setDays] = useState(90);
  const [hours,setHours] = useState(3);
  const [selected,setSelected] = useState('ALL');
  const [completed,setCompleted] = useState(loadProgress);
  const [showCompleted,setShowCompleted] = useState(true);
  useEffect(()=>{try{localStorage.setItem('gate_ec_study_topics_v1',JSON.stringify(completed));}catch{}},[completed]);
  const subjects = useMemo(() => {
    const map = new Map();
    for(const q of questions) {
      const subject = normalize(q.subject);
      if (!map.has(subject)) map.set(subject,{subject,marks:0,count:0,topics:new Map(),years:new Set()});
      const item = map.get(subject);item.marks+=q.marks;item.count++;item.years.add(q.year);
      const topic = q.topic || 'General Topic';
      if(!item.topics.has(topic))item.topics.set(topic,{topic,marks:0,count:0,questions:[],years:new Set()});
      const t = item.topics.get(topic);t.marks+=q.marks;t.count++;t.years.add(q.year);t.questions.push(q);
    }
    return [...map.values()].sort((a,b)=>{
      const x=SUBJECT_ORDER.indexOf(a.subject),y=SUBJECT_ORDER.indexOf(b.subject);
      return (x<0?99:x)-(y<0?99:y);
    }).map(subject=>({...subject,topics:[...subject.topics.values()].sort((a,b)=>b.years.size-a.years.size||b.marks-a.marks)}));
  },[questions]);

  const totals=useMemo(()=>subjects.reduce((a,s)=>a.concat(s.topics.map(t=>idFor(s.subject,t.topic))),[]),[subjects]);
  const completeCount = totals.filter(id=>completed.includes(id)).length;
  const visible=subjects.filter(s=>selected==='ALL'||s.subject===selected);
  const toggle = id=>setCompleted(prev=>prev.includes(id)?prev.filter(x=>x!==id):[...prev,id]);
  const start = (rows,name)=>{
    if(!rows.length)return;
    onStartTest({title:name+' · topic revision',paperName:'Study-plan PYQ practice · provisional source dataset',questions:rows.slice(0,30),isStudyMode:true,isUntimed:true,durationMinutes:null});
  };
  const schedule = phases.map(p=>({...p,from:Math.floor(p.start*days)+1,to:Math.floor(p.end*days)}));
  return <section className="planner-root">
    <header className="planner-head">
      <p><BookOpenCheck size={16}/> GATE EC 2027 • Personal preparation</p>
      <h2>What to study, in which order, and how to revise</h2>
      <span>A foundation-first roadmap with chapter-level tracking and quick PYQ drills. Study allocation is guidance, not a statistically validated score prediction.</span>
    </header>
    <div className="planner-warning"><AlertCircle size={18}/> Topic recurrence shown here is based only on the structurally playable subset, which has gaps across historical sessions. It must not be interpreted as complete official 2007–2026 topic weightage.</div>
    <div className="planner-tools">
      <label>Preparation horizon<select value={days} onChange={e=>setDays(Number(e.target.value))}>{[30,60,90,120].map(d=><option key={d} value={d}>{d} days</option>)}</select></label>
      <label>Daily study time<select value={hours} onChange={e=>setHours(Number(e.target.value))}>{[1,2,3,4,5,6].map(h=><option key={h} value={h}>{h} hours / day</option>)}</select></label>
      <div><strong>{days*hours} hours</strong><small>Available total study budget</small></div>
      <div><strong>{completeCount}/{totals.length}</strong><small>Topics marked complete</small></div>
    </div>
    <div className="planner-progress"><div style={{width:(totals.length?100*completeCount/totals.length:0)+'%'}}/></div>
    <section className="planner-phase-section">
      <h3><Clock size={18}/> Suggested phase structure</h3>
      <div className="planner-phases">{schedule.map((s,i)=><div key={s.name}>
        <strong>Phase {i+1} · {s.name}</strong><span>Day {s.from}–{s.to}</span><p>{s.focus}</p>
      </div>)}</div>
    </section>
    <div className="planner-section-title"><h3>Chapter checklist and targeted revision</h3><p>Order below is based primarily on conceptual prerequisites, not just historical marks. Complete the basics before attempting advanced PYQs.</p></div>
    <div className="planner-toolbar">
      <label>Subject<select value={selected} onChange={e=>setSelected(e.target.value)}>
        <option value="ALL">All subjects (foundation-first)</option>{subjects.map(s=><option value={s.subject} key={s.subject}>{s.subject}</option>)}
      </select></label>
      <label className="planner-check"><input type="checkbox" checked={showCompleted} onChange={e=>setShowCompleted(e.target.checked)}/> Show completed topics</label>
      <button type="button" onClick={()=>setCompleted([])}>Reset local checklist</button>
    </div>
    <div className="planner-subjects">{visible.map((s,i)=>{
      const entries=s.topics.filter(t=>showCompleted||!completed.includes(idFor(s.subject,t.topic)));
      return <article className="planner-subject" key={s.subject}>
        <div className="planner-subject-heading">
          <div><span>STUDY BLOCK {SUBJECT_ORDER.indexOf(s.subject)+1 || i+1}</span><h4>{s.subject}</h4></div>
          <small>{s.count} indexed-playable questions · {s.marks} marks across available records · {s.years.size} years represented</small>
        </div>
        <div className="planner-topics">{entries.map(t=>{
          const id=idFor(s.subject,t.topic), done=completed.includes(id);
          return <div className={'planner-topic '+(done?'planner-done':'')} key={id}>
            <button type="button" className="planner-checkbutton" onClick={()=>toggle(id)} aria-label={(done?'Mark incomplete: ':'Mark complete: ')+t.topic}>{done?<CheckCircle2 size={20}/>:<Circle size={20}/>}</button>
            <div><strong>{t.topic}</strong><small>{t.count} practice questions · {t.marks} marks · observed in {t.years.size} years</small></div>
            <button type="button" className="planner-practice" onClick={()=>start(t.questions,t.topic)}><Play size={13}/> Drill</button>
          </div>;
        })}</div>
        {!entries.length && <p className="planner-all-done">All visible topics completed. Enable “Show completed topics” to review them.</p>}
      </article>;
    })}</div>
    <footer className="planner-footer">Study tip: Concept → standard formulas → solved examples → PYQs → error log → spaced review. Reattempt incorrect questions after 1, 3 and 7 days. No strategy can guarantee exam marks.</footer>
  </section>;
}
