import React, { useMemo, useState } from 'react';
import { BookOpen, ExternalLink, Search, Bookmark, BookmarkCheck, Play, AlertTriangle } from 'lucide-react';
import { isPlaceholderQuestion, answerKeyLabel } from '../../contentQuality.js';
import '../../styles/question-library.css';

const YEARS = Array.from({ length: 20 }, (_, i) => 2026 - i);
const SUBJECT_NAMES = {
  Engineering_Mathematics: 'Engineering Mathematics',
  Network_Theory: 'Network Theory',
  Analog_Circuits: 'Analog Circuits',
  Digital_Circuits: 'Digital Circuits',
  Signals_and_Systems: 'Signals and Systems',
  Control_Systems: 'Control Systems',
  Electronic_Devices: 'Electronic Devices (EDC)',
  General_Aptitude: 'General Aptitude'
};
const readableSubject = value => SUBJECT_NAMES[value] || String(value || 'Unclassified').replaceAll('_', ' ');
const archiveName = (year, session) => {
  if (year === 2017) return session === 'S1' ? 'EC1-2017.pdf' : 'EC2-2017.pdf';
  if (year >= 2025) return String(year).slice(2) + '.pdf'; // compilation only
  return 'EC' + year + '.pdf';
};
const paperUrl = (year, session) =>
  'https://github.com/amitkr26/GATE-2027/blob/master/EC_SOURCE/' + archiveName(year, session);
const isRealOptions = options => Array.isArray(options) && options.length === 4 &&
  options.every(opt => opt?.text && !/^(?:Option\s*\(?[A-D]\)?|\(?[A-D]\)?)$/i.test(opt.text.trim()));
const PAGE_SIZE = 20;

export default function QuestionLibrary({ indexedQuestions, activeQuestions, bookmarks = [], onStartTest, onToggleBookmark }) {
  const [year, setYear] = useState('2026');
  const [session, setSession] = useState('ALL');
  const [subject, setSubject] = useState('ALL');
  const [type, setType] = useState('ALL');
  const [search, setSearch] = useState('');
  const [page, setPage] = useState(1);
  const [expanded, setExpanded] = useState([]);
  const [revealKeys, setRevealKeys] = useState([]);
  const readyIds = useMemo(() => new Set(activeQuestions.map(q => q.id)), [activeQuestions]);
  const activeMap = useMemo(() => new Map(activeQuestions.map(q => [q.id, q])), [activeQuestions]);
  const yearRows = useMemo(() => indexedQuestions.filter(q => String(q.year) === year), [indexedQuestions, year]);
  const sessions = useMemo(() => [...new Set(yearRows.map(q => q.session || 'Single paper'))].sort(), [yearRows]);
  const subjects = useMemo(() => [...new Set(yearRows.map(q => readableSubject(q.subject)))].sort(), [yearRows]);
  const filtered = useMemo(() => indexedQuestions.filter(q => {
    if (year !== 'ALL' && String(q.year) !== year) return false;
    if (session !== 'ALL' && (q.session || 'Single paper') !== session) return false;
    if (subject !== 'ALL' && readableSubject(q.subject) !== subject) return false;
    if (type !== 'ALL' && q.type !== type) return false;
    const needle = search.trim().toLowerCase();
    return !needle || [q.text,q.topic,q.subtopic,q.concept,q.id].some(x => String(x || '').toLowerCase().includes(needle));
  }), [indexedQuestions,year,session,subject,type,search]);

  const filteredReady = filtered.filter(q => readyIds.has(q.id)).length;
  const totalPages = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));
  const currentPage = Math.min(page, totalPages);
  const rows = filtered.slice((currentPage - 1) * PAGE_SIZE, currentPage * PAGE_SIZE);
  const chooseYear = value => {setYear(value);setSession('ALL');setSubject('ALL');setPage(1);};
  const toggle = (value, setter) => setter(old => old.includes(value) ? old.filter(x => x !== value) : [...old, value]);
  const practice = q => {
    const playable = activeMap.get(q.id);
    if (!playable) return;
    onStartTest({
      title: 'GATE ' + q.year + ' Q' + q.qn + ' — Individual PYQ',
      paperName: 'Single-question study practice (source verification may be pending)',
      questions: [playable],
      isStudyMode: true,
      isUntimed: true,
      durationMinutes: null
    });
  };

  return <section className="library-root" aria-label="Historical GATE EC question library">
    <div className="library-intro">
      <div>
        <p className="library-kicker"><BookOpen size={15}/> Search & read the archive</p>
        <h2>GATE EC Question Library · 2007–2026</h2>
        <p>Browse all indexed records, including image-only historical questions. Automated CBT attempts are enabled only when the record passes the integrity checks.</p>
      </div>
    </div>
    <div className="library-warning" role="note"><AlertTriangle size={18}/>
      <div>Not every record is source-verified. Image-only questions and missing answer options are available for reading, not automatic grading. Mathematical OCR, diagram and answer-key validation may be outstanding. For 2025–2026 the linked PDFs are solution compilations, not the original paper.</div>
    </div>
    <div className="library-toolbar">
      <label>Year<select value={year} onChange={e => chooseYear(e.target.value)}>
        <option value="ALL">All 20 years</option>
        {YEARS.map(y => <option key={y} value={y}>{y}</option>)}
      </select></label>
      <label>Session<select value={session} onChange={e=>{setSession(e.target.value);setPage(1);}}>
        <option value="ALL">All sessions</option>
        {sessions.map(s => <option key={s} value={s}>{s}</option>)}
      </select></label>
      <label>Subject<select value={subject} onChange={e=>{setSubject(e.target.value);setPage(1);}}>
        <option value="ALL">All subjects</option>
        {subjects.map(s => <option key={s} value={s}>{s}</option>)}
      </select></label>
      <label>Question type<select value={type} onChange={e=>{setType(e.target.value);setPage(1);}}>
        <option value="ALL">All types</option>
        {['MCQ','MSQ','NAT'].map(x=><option value={x} key={x}>{x}</option>)}
      </select></label>
      <label className="library-search"><Search size={15}/> <input value={search} type="search" placeholder="Search question, concept or ID" onChange={e=>{setSearch(e.target.value);setPage(1);}}/></label>
    </div>
    <div className="library-counts">
      <span><strong>{filtered.length}</strong> indexed records</span>
      <span><strong>{filteredReady}</strong> structurally playable</span>
      <span><strong>{filtered.length - filteredReady}</strong> reading only</span>
    </div>
    {!rows.length && <div className="library-empty">No questions match these filters. Try another year, session or keyword.</div>}
    <div className="library-list">
      {rows.map((q, index) => {
        const isReady = readyIds.has(q.id);
        const show = expanded.includes(q.id);
        const isBookmarked = bookmarks.includes(q.id);
        const showKey = revealKeys.includes(q.id);
        const hasOptions = isRealOptions(q.options);
        const source = paperUrl(q.year, q.session);
        return <article className="library-question" key={q.id + ':' + index}>
          <div className="library-qhead">
            <div className="library-ident">
              <strong>GATE {q.year}{q.session ? ' · ' + q.session : ''} · Q{q.qn}</strong>
              <span>{readableSubject(q.subject)} · {q.topic || 'Topic unassigned'}</span>
            </div>
            <span className={isReady?'library-state-ready':'library-state-review'}>{isReady?'Playable subset':'Reading only'}</span>
          </div>
          <p className="library-qmeta">{q.type || 'Unknown type'} · {q.marks || '?'} marks · {q.id}</p>
          <div className="library-preview">
            {isPlaceholderQuestion(q.text) ? 'Source-image question: open the record to inspect the original card.' : q.text}
          </div>
          <div className="library-actions">
            <button type="button" onClick={()=>toggle(q.id,setExpanded)}>{show?'Hide details':'Read question'}</button>
            <button type="button" disabled={!isReady} onClick={()=>practice(q)}><Play size={14}/> Practice</button>
            <button type="button" onClick={()=>onToggleBookmark(q.id)} aria-label={isBookmarked?'Remove bookmark':'Bookmark question'}>{isBookmarked?<BookmarkCheck size={14}/>:<Bookmark size={14}/>} {isBookmarked?'Saved':'Save'}</button>
            <a target="_blank" rel="noreferrer" href={source}><ExternalLink size={14}/> Source PDF</a>
          </div>
          {show && <div className="library-detail">
            {!isPlaceholderQuestion(q.text) && <p className="library-full-question">{q.text}</p>}
            {q.image ? <div className="library-image"><img src={q.image} alt={'Available source card or diagram for GATE '+q.year+' question '+q.qn} loading="lazy"/></div>
              : isPlaceholderQuestion(q.text) ? <p className="library-missing">Question statement is incomplete in the current index. Inspect the linked source PDF instead.</p> : null}
            {hasOptions && <div className="library-options">{q.options.map(opt => <div key={opt.key}><strong>({opt.key})</strong> {opt.text}</div>)}</div>}
            {isReady ? <>
              <button type="button" className="library-answer-toggle" onClick={()=>toggle(q.id,setRevealKeys)}>{showKey?'Hide supplied answer':'Reveal supplied answer'}</button>
              {showKey && <p className="library-supplied-answer">{answerKeyLabel}: <strong>{q.answer}</strong></p>}
            </> : <p className="library-missing">Automatic grading disabled because the record is incomplete or not structurally validated.</p>}
          </div>}
        </article>;
      })}
    </div>
    <div className="library-pagination">
      <button type="button" disabled={currentPage === 1} onClick={()=>{setPage(p=>p-1);setExpanded([]);}}>Previous</button>
      <span>Page {currentPage} / {totalPages}</span>
      <button type="button" disabled={currentPage === totalPages} onClick={()=>{setPage(p=>p+1);setExpanded([]);}}>Next</button>
    </div>
  </section>;
}
