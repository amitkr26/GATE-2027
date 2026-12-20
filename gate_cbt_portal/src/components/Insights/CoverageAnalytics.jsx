import React, { useMemo, useState } from 'react';
import { Activity, BookOpen, ShieldAlert, BarChart3, FileText, Play, Filter } from 'lucide-react';
import '../../styles/coverage-analytics.css';

const YEARS = Array.from({ length: 20 }, (_, i) => 2026 - i);
const SOURCE_FILES = year => {
  if (year === 2017) return [
    { session: 'S1', name: '2017 Session 1', file: 'EC1-2017.pdf' },
    { session: 'S2', name: '2017 Session 2', file: 'EC2-2017.pdf' }
  ];
  if (year >= 2025) return [{ session: '', name: 'Coaching compilation (answer key not independently verified)', file: year === 2025 ? '25.pdf' : '26.pdf' }];
  return [{ session: '', name: 'Source paper', file: 'EC' + year + '.pdf' }];
};

const pdfUrl = name => 'https://github.com/amitkr26/GATE-2027/blob/master/EC_SOURCE/' + encodeURIComponent(name);
const sessionLabel = value => value || 'Single paper';
const number = n => new Intl.NumberFormat('en-IN').format(n);

export default function CoverageAnalytics({ allQuestions, indexedQuestions, quarantined, onStartTest }) {
  const [year, setYear] = useState('ALL');
  const [subject, setSubject] = useState('ALL');
  const [search, setSearch] = useState('');
  const [expandedSourceYear, setExpandedSourceYear] = useState(2026);
  const all = indexedQuestions || allQuestions;
  const flagged = quarantined || [];

  const activeIds = useMemo(() => new Set(allQuestions.map(q => q.id)), [allQuestions]);
  const stats = useMemo(() => {
    const byYear = new Map(YEARS.map(y => [y, { indexed: 0, playable: 0, marks: 0, sessions: new Map() }]));
    for (const q of all) {
      if (!byYear.has(q.year)) continue;
      const row = byYear.get(q.year);
      row.indexed++;
      const session = sessionLabel(q.session);
      if (!row.sessions.has(session)) row.sessions.set(session, { indexed: 0, playable: 0, marks: 0 });
      const s = row.sessions.get(session);
      s.indexed++;
      if (activeIds.has(q.id)) {
        row.playable++;
        row.marks += q.marks || 0;
        s.playable++;
        s.marks += q.marks || 0;
      }
    }
    return byYear;
  }, [all, activeIds]);

  const subjects = useMemo(() => [...new Set(allQuestions.map(q => q.subject))].sort(), [allQuestions]);
  const filtered = useMemo(() => allQuestions.filter(q => (
    (year === 'ALL' || q.year === Number(year)) &&
    (subject === 'ALL' || q.subject === subject) &&
    (!search.trim() || [q.topic, q.subtopic, q.concept, q.text].some(t => String(t || '').toLowerCase().includes(search.trim().toLowerCase())))
  )), [allQuestions, year, subject, search]);

  const topics = useMemo(() => {
    const map = new Map();
    for (const q of filtered) {
      const key = q.subject + '\u0001' + (q.topic || 'Unclassified');
      if (!map.has(key)) map.set(key, { subject: q.subject, topic: q.topic || 'Unclassified', count: 0, marks: 0, years: new Set(), questions: [] });
      const t = map.get(key);
      t.count++;
      t.marks += q.marks || 0;
      t.years.add(q.year);
      t.questions.push(q);
    }
    return [...map.values()].sort((a, b) => b.marks - a.marks || b.count - a.count || a.topic.localeCompare(b.topic));
  }, [filtered]);

  const subjectRows = useMemo(() => {
    const map = new Map();
    for (const q of filtered) {
      if (!map.has(q.subject)) map.set(q.subject, { subject: q.subject, questions: 0, marks: 0, years: new Set() });
      const row = map.get(q.subject);
      row.questions++;
      row.marks += q.marks || 0;
      row.years.add(q.year);
    }
    return [...map.values()].sort((a, b) => b.marks - a.marks);
  }, [filtered]);

  const playable = allQuestions.length;
  const total = all.length;
  const maxSubjectMarks = Math.max(1, ...subjectRows.map(x => x.marks));

  function launchPractice(rows, title) {
    if (!rows.length) return;
    onStartTest({
      title,
      paperName: 'GATE EC — filtered previous-year-question practice',
      questions: [...rows].sort((a, b) => a.year - b.year || a.qn - b.qn),
      isStudyMode: true,
      isUntimed: true,
      durationMinutes: null
    });
  }

  return (
    <section className="insights-root" aria-label="Year-wise question analytics and source audit">
      <div className="insights-heading">
        <div>
          <p className="insights-kicker"><BarChart3 size={15}/> PYQ intelligence • 2007–2026</p>
          <h2>Year-wise, subject-wise and chapter-wise analysis</h2>
          <p>Every number below comes from the currently playable, machine-validated question subset, not a claimed census of every GATE session.</p>
        </div>
      </div>

      <div className="insights-metrics">
        <div><strong>{number(total)}</strong><span>Indexed question records</span></div>
        <div><strong>{number(playable)}</strong><span>Playable after automated checks</span></div>
        <div><strong>{number(flagged.length)}</strong><span>Withheld for data-quality issues</span></div>
        <div><strong>{stats.size}</strong><span>Exam years in inventory</span></div>
      </div>
      <div className="insights-notice" role="note"><ShieldAlert size={19}/>
        <div><strong>Source accuracy policy.</strong> A paper can exist in the archive without being safe for automatic grading. Placeholder options, missing formulae, ambiguous solutions and unresolved original/compilation option order are withheld from playable tests. This is a practice-ready subset, <em>not</em> a guarantee of 100% official verification. Statistics are incomplete where papers have fewer playable questions.</div>
      </div>

      <div className="insights-panel">
        <h3><Filter size={18}/> Filter the historical data</h3>
        <div className="insights-filters">
          <label>Exam year
            <select value={year} onChange={e => setYear(e.target.value)}>
              <option value="ALL">All years (2007–2026)</option>
              {YEARS.map(y => <option key={y} value={y}>{y}</option>)}
            </select>
          </label>
          <label>Subject
            <select value={subject} onChange={e => setSubject(e.target.value)}>
              <option value="ALL">All subjects</option>
              {subjects.map(s => <option key={s} value={s}>{s}</option>)}
            </select>
          </label>
          <label>Topic, concept or question text
            <input type="search" value={search} onChange={e => setSearch(e.target.value)} placeholder="e.g., Laplace, MOSFET, Nyquist"/>
          </label>
          <button type="button" onClick={() => {setYear('ALL');setSubject('ALL');setSearch('');}}>Reset filters</button>
        </div>
        <p className="insights-resultline">{number(filtered.length)} playable questions match your filters, worth {number(filtered.reduce((s,q) => s + q.marks, 0))} marks across indexed papers.</p>
      </div>

      <div className="insights-two-columns">
        <section className="insights-panel">
          <h3><Activity size={18}/> Subject distribution</h3>
          {subjectRows.length ? subjectRows.map(s => <div className="insights-subject" key={s.subject}>
            <div className="insights-subject-line"><strong>{s.subject}</strong><span>{s.questions} Q · {s.marks} marks</span></div>
            <div className="insights-track"><div style={{ width: (s.marks / maxSubjectMarks * 100) + '%' }}/></div>
            <small>{s.years.size} distinct years in the filtered playable subset</small>
          </div>) : <p>No playable matches for these filters.</p>}
        </section>

        <section className="insights-panel">
          <h3><BookOpen size={18}/> Repeated topics and chapters</h3>
          <p className="insights-hint">Occurrences mean questions on the same tagged topic, not necessarily identical questions.</p>
          <div className="insights-table-scroll">
            <table className="insights-table">
              <thead><tr><th>Topic / subject</th><th>Q</th><th>Marks</th><th>Years</th><th>Practice</th></tr></thead>
              <tbody>{topics.slice(0, 40).map(t => <tr key={t.subject + t.topic}>
                <td><strong>{t.topic}</strong><small>{t.subject}</small></td>
                <td>{t.count}</td><td>{t.marks}</td><td>{t.years.size}</td>
                <td><button type="button" onClick={() => launchPractice(t.questions, t.topic + ' — PYQ topic practice')} aria-label={'Practice ' + t.topic}><Play size={13}/> Practice</button></td>
              </tr>)}</tbody>
            </table>
          </div>
          {topics.length > 40 && <p className="insights-hint">Showing the 40 highest-count/weightage topics. Narrow the subject or year to inspect others.</p>}
        </section>
      </div>

      <section className="insights-panel">
        <h3><FileText size={18}/> Year and session coverage audit</h3>
        <p className="insights-hint">A 65-question historical paper is only a full-paper CBT when all 65 questions and 100 marks pass validation. Partial papers remain available as drills.</p>
        <div className="insights-table-scroll">
          <table className="insights-table">
            <thead><tr><th>Year</th><th>Indexed</th><th>Playable</th><th>Playable marks</th><th>Read source</th></tr></thead>
            <tbody>{YEARS.map(y => {
              const st = stats.get(y);
              return <React.Fragment key={y}><tr>
                <td><strong>{y}</strong></td>
                <td>{st.indexed}</td><td>{st.playable}</td><td>{st.marks}</td>
                <td><button type="button" onClick={() => setExpandedSourceYear(expandedSourceYear === y ? null : y)}>{expandedSourceYear === y ? 'Hide PDF links' : 'PDFs / sessions'}</button></td>
              </tr>
              {expandedSourceYear === y && <tr className="insights-expanded"><td colSpan={5}>
                <div className="insights-source-list">
                  {SOURCE_FILES(y).map(file => <a key={file.file} href={pdfUrl(file.file)} target="_blank" rel="noreferrer"><FileText size={15}/>{file.name} · {file.file}</a>)}
                  {[...st.sessions.entries()].map(([name, s]) => <span key={name}>{name}: {s.playable}/{s.indexed} ready ({s.marks} marks)</span>)}
                </div>
              </td></tr>}
              </React.Fragment>;
            })}</tbody>
          </table>
        </div>
      </section>
    </section>
  );
}
