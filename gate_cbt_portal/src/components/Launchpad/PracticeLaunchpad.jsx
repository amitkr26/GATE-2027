import React, { useState, useMemo } from 'react';
import { 
  Zap, 
  BookOpen, 
  Award, 
  Clock, 
  Cpu, 
  Radio, 
  Activity, 
  BarChart3,
  Sliders, 
  GitBranch, 
  Compass, 
  Layers, 
  BookmarkCheck,
  Sparkles,
  ArrowRight,
  Search,
  X
} from 'lucide-react';
import '../../styles/launchpad.css';
import { fullMock, shuffle } from '../../examIntegrity.js';
import CoverageAnalytics from '../Insights/CoverageAnalytics.jsx';
import QuestionLibrary from '../Library/QuestionLibrary.jsx';
import StudyPlanner from '../Study/StudyPlanner.jsx';
import LearningBank from '../Study/LearningBank.jsx';

// Subject icon mapping
const SUBJECT_ICONS = {
  "Network Theory": <Zap size={22} />,
  "Digital Circuits": <Cpu size={22} />,
  "Electromagnetics (EMT)": <Radio size={22} />,
  "Electronic Devices (EDC)": <Layers size={22} />,
  "Analog Circuits": <Activity size={22} />,
  "Signals and Systems": <Sliders size={22} />,
  "Control Systems": <Compass size={22} />,
  "Communications": <GitBranch size={22} />,
  "Engineering Mathematics": <Sparkles size={22} />,
  "General Aptitude": <BookOpen size={22} />
};

export default function PracticeLaunchpad({ 
  allQuestions, 
  onStartTest, 
  bookmarks = [],
  history = [],
  indexedQuestions = [],
  quarantined = [],
  onToggleBookmark = () => {}
}) {
  const [activeTab, setActiveTab] = useState('home'); // 'insights' | 'topics' | 'mocks' | 'years' | 'history'
  const [selectedSubject, setSelectedSubject] = useState('Network Theory');
  const [selectedTopics, setSelectedTopics] = useState(['ALL']); // Multi-topic selection
  const [searchQuery, setSearchQuery] = useState('');
  const [questionCount, setQuestionCount] = useState(15);
  const [practiceMode, setPracticeMode] = useState('study'); // 'study' | 'exam'
  const [marksFilter, setMarksFilter] = useState('ALL');
  const [typeFilter, setTypeFilter] = useState('ALL');
  const [yearRange] = useState('ALL'); // 'ALL' | 'RECENT' | 'CLASSIC'

  // Extract all subjects and their topic structures
  const subjectMap = useMemo(() => {
    const map = {};
    allQuestions.forEach(q => {
      const s = q.subject;
      if (!map[s]) {
        map[s] = { count: 0, topics: {} };
      }
      map[s].count++;
      const t = q.topic || 'General Topic';
      map[s].topics[t] = (map[s].topics[t] || 0) + 1;
    });
    return map;
  }, [allQuestions]);

  const subjectsList = Object.keys(subjectMap);

  // Available topics for selected subject
  const currentTopics = useMemo(() => {
    if (!selectedSubject || !subjectMap[selectedSubject]) return [];
    return Object.entries(subjectMap[selectedSubject].topics).sort((a, b) => b[1] - a[1]);
  }, [selectedSubject, subjectMap]);

  // Toggle multi-topic selection
  const toggleTopic = (topicName) => {
    if (topicName === 'ALL') {
      setSelectedTopics(['ALL']);
    } else {
      let current = selectedTopics.filter(t => t !== 'ALL');
      if (current.includes(topicName)) {
        current = current.filter(t => t !== topicName);
        if (current.length === 0) current = ['ALL'];
      } else {
        current.push(topicName);
      }
      setSelectedTopics(current);
    }
  };

  // Filter questions matching current selections & search
  const filteredQuestions = useMemo(() => {
    const query = searchQuery.trim().toLowerCase();
    return allQuestions.filter(q => {
      if (query) {
        const matchText = (q.text || '').toLowerCase().includes(query);
        const matchTopic = (q.topic || '').toLowerCase().includes(query);
        const matchSubj = (q.subject || '').toLowerCase().includes(query);
        const matchConcept = (q.concept || '').toLowerCase().includes(query);
        if (!matchText && !matchTopic && !matchSubj && !matchConcept) return false;
      } else {
        if (selectedSubject && q.subject !== selectedSubject) return false;
        if (!selectedTopics.includes('ALL') && !selectedTopics.includes(q.topic)) return false;
      }
      if (marksFilter !== 'ALL' && q.marks !== parseInt(marksFilter)) return false;
      if (typeFilter !== 'ALL' && q.type !== typeFilter) return false;
      if (yearRange === 'RECENT' && q.year < 2020) return false;
      if (yearRange === 'CLASSIC' && (q.year < 2012 || q.year > 2019)) return false;
      return true;
    });
  }, [allQuestions, selectedSubject, selectedTopics, searchQuery, marksFilter, typeFilter, yearRange]);

  // Launch test handler
  const handleLaunchConfiguredTest = () => {
    const pool = shuffle(filteredQuestions);
    const count = questionCount === 'ALL' ? pool.length : Math.min(parseInt(questionCount), pool.length);
    const selectedPool = pool.slice(0, count);

    const topicLabel = selectedTopics.includes('ALL') 
      ? 'All Topics' 
      : selectedTopics.join(' + ');

    const title = searchQuery.trim() 
      ? `Search Drill: "${searchQuery}" (${selectedPool.length} Qs)`
      : `${selectedSubject} - ${topicLabel}`;

    onStartTest({
      title,
      paperName: `GATE ECE CBT Practice (${practiceMode === 'study' ? 'Study Mode' : 'Exam Mode'})`,
      questions: selectedPool,
      isStudyMode: practiceMode === 'study',
      isUntimed: practiceMode === 'study',
      durationMinutes: practiceMode === 'study' ? null : Math.ceil(count * 2.5)
    });
  };

  // Launch Full 65-Q Mock
  const handleLaunchFullMock = () => {
    const fullPool = fullMock(allQuestions);
    if (!fullPool) { window.alert('Not enough structurally playable questions to generate this 100-mark practice mock. Use topic practice instead.'); return; }

    onStartTest({
      title: "GATE ECE 2027 Full Practice Mock",
      paperName: "Electronics and Communication Engineering (EC) - 65 Qs / 100 Marks",
      questions: fullPool,
      isStudyMode: false,
      isUntimed: false,
      durationMinutes: 180
    });
  };

  // An independent year/session is never merged with a different paper.
  const handleLaunchYearExam = (year, session = 'Single paper') => {
    const selected = allQuestions.filter(q => q.year === year && (q.session || 'Single paper') === session).sort((a, b) => a.qn - b.qn);
    if (!selected.length) return;
    const marks = selected.reduce((total, q) => total + q.marks, 0);
    const fullPaper = selected.length === 65 && marks === 100;
    onStartTest({
      title: fullPaper ? `GATE EC ${year} ${session} — complete year paper` : `GATE EC ${year} ${session} — partial validated PYQ drill (${selected.length}/65 questions)`,
      paperName: fullPaper ? 'Historical GATE EC paper · 65 questions / 100 marks' : 'Partial practice · not a complete official examination paper',
      questions: selected,
      isStudyMode: false,
      isUntimed: false,
      durationMinutes: fullPaper ? 180 : Math.max(15, Math.ceil(selected.length * 180 / 65))
    });
  };

  // Launch Bookmarks Practice
  const handleLaunchBookmarks = () => {
    const bookmarkedQs = allQuestions.filter(q => bookmarks.includes(q.id));
    if (bookmarkedQs.length === 0) return;

    onStartTest({
      title: `Bookmarked Questions Revision (${bookmarkedQs.length} Qs)`,
      paperName: "GATE ECE Personalized Revision Session",
      questions: bookmarkedQs,
      isStudyMode: true,
      isUntimed: true,
      durationMinutes: null
    });
  };

  return (
    <div className="launch-container">
      {/* Hero Banner */}
      <header className="launch-hero">
        <div className="launch-hero-inner">
          <div>
            <div className="hero-tag">
              <Zap size={14} /> Berojgar Academy • GATE EC aspirant hub
            </div>
            <h1 className="hero-title">Berojgar Academy — GATE EC 2027</h1>
            <p className="hero-subtitle">
              Your dedicated Electronics and Communication Engineering preparation hub: study planning, chapter practice, PYQs, mock tests and revision.
            </p>
          </div>

          <div className="hero-stats-row">
            <div className="hero-stat-card">
              <div className="hero-stat-num">{allQuestions.length}</div>
              <div className="hero-stat-label">Playable Qs</div>
            </div>
            <div className="hero-stat-card">
              <div className="hero-stat-num">{new Set(allQuestions.map(q => q.subject)).size}</div>
              <div className="hero-stat-label">Subjects</div>
            </div>
            <div className="hero-stat-card">
              <div className="hero-stat-num">{new Set(allQuestions.map(q => q.subject + '/' + (q.topic || 'Other'))).size}</div>
              <div className="hero-stat-label">Topics</div>
            </div>
            <div className="hero-stat-card">
              <div className="hero-stat-num">2007–26</div>
              <div className="hero-stat-label">Coverage</div>
            </div>
          </div>
        </div>
      </header>

      {/* Tabs */}
      <div className="launch-tabs-bar">
        <div className="launch-tabs-inner">
          <button type="button" className={`launch-tab-btn ${activeTab === "learn" ? "active" : ""}`} onClick={()=>setActiveTab("learn")}><BookOpen size={16}/> Notes & Formulas</button>
          <button type="button" className={`launch-tab-btn ${activeTab === "home" ? "active" : ""}`} onClick={()=>setActiveTab("home")}><BookOpen size={16}/> Preparation Hub</button>
          <button
            type="button"
            className={`launch-tab-btn ${activeTab === 'insights' ? 'active' : ''}`}
            onClick={() => setActiveTab('insights')}
          >
            <BarChart3 size={16} /> Year-wise & Topic Analysis
          </button>
          <button 
            className={`launch-tab-btn ${activeTab === 'topics' ? 'active' : ''}`}
            onClick={() => setActiveTab('topics')}
          >
            <Zap size={16} /> Topic & Subject Practice
          </button>
          <button 
            className={`launch-tab-btn ${activeTab === 'mocks' ? 'active' : ''}`}
            onClick={() => setActiveTab('mocks')}
          >
            <Award size={16} /> Full 65-Q CBT Mocks
          </button>
          <button type="button" className={`launch-tab-btn ${activeTab === 'study' ? 'active' : ''}`} onClick={() => setActiveTab('study')}>
            <BookOpen size={16} /> Study Planner
          </button>
          <button type="button" className={`launch-tab-btn ${activeTab === 'library' ? 'active' : ''}`} onClick={() => setActiveTab('library')}>
            <BookOpen size={16} /> Question Library
          </button>
          <button 
            className={`launch-tab-btn ${activeTab === 'years' ? 'active' : ''}`}
            onClick={() => setActiveTab('years')}
          >
            <Clock size={16} /> Past Year Papers (2007-2026)
          </button>
          <button 
            className={`launch-tab-btn ${activeTab === 'history' ? 'active' : ''}`}
            onClick={() => setActiveTab('history')}
          >
            <BookmarkCheck size={16} /> Bookmarks & Revision ({bookmarks.length})
          </button>
          <button type="button" onClick={() => setActiveTab('insights')} className="launch-tab-btn" style={{fontWeight:700}}>
            <BarChart3 size={16} /> Live PYQ Analytics
          </button>
        </div>
      </div>

      {/* Body Area */}
      <main className="launch-body">
        {activeTab === 'learn' && <LearningBank questions={allQuestions} onStartTest={onStartTest}/>}
        {activeTab === 'home' && <section>
          <div className="section-head"><div><h2 className="section-head-title">Your GATE EC preparation dashboard</h2><p className="section-head-desc">Learn the fundamentals, practice previous-year questions and track your progress.</p></div></div>
          <div className="preset-cards-grid">
            {[
              ['learn','Concept notes & formulas','Read foundational concepts, examples and common mistakes.'],
              ['study','Study roadmap','Plan your preparation and track chapter completion.'],
              ['topics','Subject-wise practice','Choose a subject, topic and question type.'],
              ['library','PYQ library','Browse indexed questions from 2007–2026.'],
              ['years','Previous-year papers','Choose a year and session for timed practice.'],
              ['insights','Historical analytics','Explore topic frequency and source coverage.'],
              ['mocks','Mock tests','Practice under timed GATE-style conditions.'],
              ['history','My revision','Review bookmarks and past scores.']
            ].map(([tab,title,description])=><article className="preset-card" key={tab}><h3 className="preset-head">{title}</h3><p className="preset-meta">{description}</p><button type="button" className="preset-btn" onClick={()=>setActiveTab(tab)}>Explore <ArrowRight size={14}/></button></article>)}
          </div>
          <div className="section-head" style={{marginTop:28}}><div><h2 className="section-head-title">Explore all ten subjects</h2><p className="section-head-desc">Start with foundations before advanced problem solving.</p></div></div>
          <div className="subjects-grid">{Object.keys(SUBJECT_ICONS).map(subject=><button type="button" key={subject} className="subj-card" onClick={()=>{setSelectedSubject(subject);setSelectedTopics(['ALL']);setSearchQuery('');setActiveTab('topics');}}><div className="subj-icon-wrap">{SUBJECT_ICONS[subject]}</div><strong>{subject}</strong><span>{subjectMap[subject]?.count || 0} playable questions</span></button>)}</div>
          <p style={{marginTop:20,color:'#64748b'}}>Source verification is ongoing. The indexed archive is not a certified complete collection of official papers.</p>
        </section>}

        {activeTab === 'study' && (
          <StudyPlanner questions={allQuestions} onStartTest={onStartTest}/>
        )}
        {activeTab === 'library' && (
          <QuestionLibrary indexedQuestions={indexedQuestions} activeQuestions={allQuestions} bookmarks={bookmarks} onStartTest={onStartTest} onToggleBookmark={onToggleBookmark}/>
        )}
        {activeTab === 'insights' && (
          <CoverageAnalytics allQuestions={allQuestions} indexedQuestions={indexedQuestions} quarantined={quarantined} onStartTest={onStartTest}/>
        )}
        {/* Instant Search Bar */}
        <div style={{ background: '#ffffff', border: '1.5px solid #cbd5e0', borderRadius: '8px', padding: '12px 16px', marginBottom: '24px', display: 'flex', alignItems: 'center', gap: '12px', boxShadow: '0 2px 6px rgba(0,0,0,0.04)' }}>
          <Search size={20} color="#718096" />
          <input
            type="text"
            placeholder="Search questions by concept or keyword (e.g. Thevenin, Nyquist, Smith Chart, MOSFET, Fourier, K-Map)..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            style={{ border: 'none', outline: 'none', width: '100%', fontSize: '14px', color: '#2d3748', background: 'transparent' }}
          />
          {searchQuery && (
            <button
              type="button"
              onClick={() => setSearchQuery('')}
              style={{ background: 'transparent', border: 'none', cursor: 'pointer', color: '#718096' }}
            >
              <X size={18} />
            </button>
          )}
        </div>

        {searchQuery.trim() && (
          <div style={{ background: '#ebf8ff', border: '1px solid #bee3f8', padding: '12px 18px', borderRadius: '8px', marginBottom: '24px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <div>
              <strong style={{ color: '#2b6cb0' }}>Search Active:</strong> Showing {filteredQuestions.length} questions matching "{searchQuery}"
            </div>
            <button
              type="button"
              className="btn-start-test"
              style={{ padding: '8px 18px', fontSize: '13px' }}
              onClick={handleLaunchConfiguredTest}
              disabled={filteredQuestions.length === 0}
            >
              <Zap size={14} /> Practice Search Results ({filteredQuestions.length})
            </button>
          </div>
        )}

        {activeTab === 'topics' && !searchQuery.trim() && (
          <div>
            {/* Step 1: Select Subject */}
            <div className="section-head">
              <div>
                <h2 className="section-head-title">1. Select GATE ECE Subject</h2>
                <div className="section-head-desc">Choose any of the 10 official syllabus areas to practice</div>
              </div>
            </div>

            <div className="subjects-grid">
              {subjectsList.map(subj => {
                const isSelected = selectedSubject === subj;
                const info = subjectMap[subj];
                const topicCount = Object.keys(info.topics).length;

                return (
                  <div 
                    key={subj}
                    className={`subj-card ${isSelected ? 'selected' : ''}`}
                    onClick={() => {
                      setSelectedSubject(subj);
                      setSelectedTopics(['ALL']);
                    }}
                  >
                    <div className="subj-card-top">
                      <div className="subj-icon-wrap">
                        {SUBJECT_ICONS[subj] || <Zap size={22} />}
                      </div>
                      <span className="subj-badge-count">{info.count} Qs</span>
                    </div>
                    <div>
                      <h3 className="subj-title">{subj}</h3>
                      <p className="subj-topics-summary">{topicCount} Topics Available</p>
                    </div>
                    <div className="subj-card-footer">
                      <span>{isSelected ? '✓ Selected' : 'Click to Select'}</span>
                      <ArrowRight size={14} />
                    </div>
                  </div>
                );
              })}
            </div>

            {/* Step 2 & 3: Topic Selection & Test Configuration */}
            {selectedSubject && (
              <div className="config-panel">
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '14px' }}>
                  <h3 className="config-step-title" style={{ margin: 0 }}>
                    <Sliders size={18} /> 
                    2. Select Topic(s) for {selectedSubject}
                  </h3>
                  <span style={{ fontSize: '12px', color: '#718096' }}>
                    Click multiple topics to practice a mixed session
                  </span>
                </div>

                <div className="topics-chips-grid">
                  <button 
                    type="button"
                    className={`topic-chip ${selectedTopics.includes('ALL') ? 'active' : ''}`}
                    onClick={() => toggleTopic('ALL')}
                  >
                    All Topics in {selectedSubject}
                    <span className="topic-count-pill">{subjectMap[selectedSubject]?.count}</span>
                  </button>

                  {currentTopics.map(([topicName, count]) => {
                    const isChipActive = !selectedTopics.includes('ALL') && selectedTopics.includes(topicName);
                    return (
                      <button
                        key={topicName}
                        type="button"
                        className={`topic-chip ${isChipActive ? 'active' : ''}`}
                        onClick={() => toggleTopic(topicName)}
                      >
                        {topicName}
                        <span className="topic-count-pill">{count}</span>
                      </button>
                    );
                  })}
                </div>

                <h3 className="config-step-title" style={{ marginTop: '20px' }}>
                  <Activity size={18} />
                  3. Practice Configuration & Mode
                </h3>

                <div className="config-options-grid">
                  {/* Mode: Study vs Exam */}
                  <div className="config-item">
                    <label className="config-label">Practice Mode</label>
                    <div className="mode-toggle-group">
                      <button
                        type="button"
                        className={`mode-toggle-btn ${practiceMode === 'study' ? 'active' : ''}`}
                        onClick={() => setPracticeMode('study')}
                      >
                        <BookOpen size={14} /> Study Mode
                      </button>
                      <button
                        type="button"
                        className={`mode-toggle-btn ${practiceMode === 'exam' ? 'active' : ''}`}
                        onClick={() => setPracticeMode('exam')}
                      >
                        <Clock size={14} /> Exam CBT Mode
                      </button>
                    </div>
                    <span style={{ fontSize: '11px', color: '#718096' }}>
                      {practiceMode === 'study' 
                        ? 'Available solution notes shown during practice; some records may lack worked steps.'
                        : 'Timed CBT-style practice; available solutions revealed after submission.'
                      }
                    </span>
                  </div>

                  {/* Question Count */}
                  <div className="config-item">
                    <label className="config-label">No. of Questions</label>
                    <select 
                      className="config-select"
                      value={questionCount}
                      onChange={(e) => setQuestionCount(e.target.value)}
                    >
                      <option value={5}>5 Questions (Quick Drill)</option>
                      <option value={10}>10 Questions (Standard)</option>
                      <option value={15}>15 Questions (Focused)</option>
                      <option value={20}>20 Questions (In-Depth)</option>
                      <option value={30}>30 Questions (Sprint)</option>
                      <option value="ALL">All Available ({filteredQuestions.length} Qs)</option>
                    </select>
                  </div>

                  {/* Marks Filter */}
                  <div className="config-item">
                    <label className="config-label">Marks Filter</label>
                    <select 
                      className="config-select"
                      value={marksFilter}
                      onChange={(e) => setMarksFilter(e.target.value)}
                    >
                      <option value="ALL">All Marks (1 & 2 Marks)</option>
                      <option value="1">1 Mark Questions Only</option>
                      <option value="2">2 Mark Questions Only</option>
                    </select>
                  </div>

                  {/* Question Type Filter */}
                  <div className="config-item">
                    <label className="config-label">Question Type</label>
                    <select 
                      className="config-select"
                      value={typeFilter}
                      onChange={(e) => setTypeFilter(e.target.value)}
                    >
                      <option value="ALL">All Types (MCQ, NAT, MSQ)</option>
                      <option value="MCQ">MCQs Only</option>
                      <option value="NAT">NAT (Numerical) Only</option>
                      <option value="MSQ">MSQs Only</option>
                    </select>
                  </div>
                </div>

                {/* Launch Action */}
                <div className="launch-action-bar">
                  <div style={{ fontSize: '13px', color: '#4a5568' }}>
                    <strong>{filteredQuestions.length}</strong> matching questions in pool
                  </div>
                  <button
                    type="button"
                    className="btn-start-test"
                    onClick={handleLaunchConfiguredTest}
                    disabled={filteredQuestions.length === 0}
                  >
                    <Zap size={18} />
                    <span>Start CBT-style practice</span>
                  </button>
                </div>
              </div>
            )}
          </div>
        )}

        {/* Full 65-Q CBT Mocks Tab */}
        {activeTab === 'mocks' && (
          <div>
            <div className="section-head">
              <div>
                <h2 className="section-head-title">Full GATE ECE CBT Mock Tests</h2>
                <div className="section-head-desc">
                  Attempt a 3-hour, 65-question, 100-mark GATE-style practice simulation
                </div>
              </div>
            </div>

            <div className="preset-cards-grid">
              <div className="preset-card" style={{ borderTop: '4px solid #3182ce' }}>
                <div>
                  <h3 className="preset-head">All-India GATE ECE Mock Test #1</h3>
                  <p className="preset-meta">65 Questions • 100 Marks • 180 Minutes • Negative Marking Active</p>
                  <p style={{ fontSize: '12.5px', color: '#4a5568', lineHeight: '1.5' }}>
                    Comprehensive full-syllabus simulation featuring 10 General Aptitude + 55 EC/Math questions sampled from the structurally playable database; not an original past-year paper.
                  </p>
                </div>
                <button 
                  type="button" 
                  className="btn-start-test" 
                  style={{ marginTop: '16px', width: '100%', justifyContent: 'center' }}
                  onClick={handleLaunchFullMock}
                >
                  <Clock size={16} /> Start Full 3-Hour CBT Mock
                </button>
              </div>

              <div className="preset-card" style={{ borderTop: '4px solid #38a169' }}>
                <div>
                  <h3 className="preset-head">Core Electronics Mega Sprint (40 Qs)</h3>
                  <p className="preset-meta">40 Questions • 65 Marks • 90 Minutes • Networks, EDC, Analog, Digital, EMT</p>
                  <p style={{ fontSize: '12.5px', color: '#4a5568', lineHeight: '1.5' }}>
                    Focused on circuit design, semiconductor physics, and electromagnetic propagation.
                  </p>
                </div>
                <button 
                  type="button" 
                  className="preset-btn"
                  style={{ marginTop: '16px', background: '#38a169', color: '#ffffff', border: 'none' }}
                  onClick={() => {
                    const corePool = allQuestions
                      .filter(q => ['Network Theory', 'Digital Circuits', 'Analog Circuits', 'Electronic Devices (EDC)', 'Electromagnetics (EMT)'].includes(q.subject))
                      .sort(() => Math.random() - 0.5)
                      .slice(0, 40);

                    onStartTest({
                      title: "Core Electronics Mega Sprint (40 Qs)",
                      paperName: "Networks, EDC, Analog, Digital, EMT",
                      questions: corePool,
                      isStudyMode: false,
                      isUntimed: false,
                      durationMinutes: 90
                    });
                  }}
                >
                  Launch Core Sprint
                </button>
              </div>

              <div className="preset-card" style={{ borderTop: '4px solid #805ad5' }}>
                <div>
                  <h3 className="preset-head">Signals, Systems & Comms Sprint (30 Qs)</h3>
                  <p className="preset-meta">30 Questions • 45 Marks • 70 Minutes • Signals, Controls & Communications</p>
                  <p style={{ fontSize: '12.5px', color: '#4a5568', lineHeight: '1.5' }}>
                    Focus on Fourier, Laplace, state-space, transfer functions, and digital modulation.
                  </p>
                </div>
                <button 
                  type="button" 
                  className="preset-btn"
                  style={{ marginTop: '16px', background: '#805ad5', color: '#ffffff', border: 'none' }}
                  onClick={() => {
                    const pool = allQuestions
                      .filter(q => ['Signals and Systems', 'Control Systems', 'Communications'].includes(q.subject))
                      .sort(() => Math.random() - 0.5)
                      .slice(0, 30);

                    onStartTest({
                      title: "Signals, Systems & Comms Sprint",
                      paperName: "Signals, Controls & Communications",
                      questions: pool,
                      isStudyMode: false,
                      isUntimed: false,
                      durationMinutes: 70
                    });
                  }}
                >
                  Launch Signals Sprint
                </button>
              </div>
            </div>
          </div>
        )}

        {/* Past Year Papers (2007-2026) */}
        {activeTab === 'years' && (
          <div>
            <div className="section-head">
              <div>
                <h2 className="section-head-title">GATE EC Year-wise Papers · 2007–2026</h2>
                <div className="section-head-desc">Choose an exam session. A complete year paper requires 65 playable questions worth 100 marks; smaller sets are explicitly partial practice.</div>
              </div>
            </div>
            <div style={{background:'#fff8ea',padding:'14px 16px',border:'1px solid #f2d19d',borderRadius:8,marginBottom:20,color:'#75521a',fontSize:13,lineHeight:1.5}}>
              Source PDF links and a session-by-session audit are available in <button type="button" onClick={() => setActiveTab('insights')} style={{background:'transparent',border:0,color:'#165f97',textDecoration:'underline',cursor:'pointer',fontWeight:700}}>Year-wise &amp; Topic Analysis</button>. Missing or placeholder-option questions are withheld from graded tests.
            </div>
            <div style={{display:'grid',gridTemplateColumns:'repeat(auto-fill, minmax(235px, 1fr))',gap:14}}>
              {Array.from({length:20},(_,i)=>2026-i).map(year => {
                const source = indexedQuestions.filter(q => q.year === year);
                const sessions = [...new Set(source.map(q => q.session || 'Single paper'))];
                const names = sessions.length ? sessions : ['Single paper'];
                const ready = allQuestions.filter(q => q.year === year);
                return (
                  <div key={year} className="subj-card" style={{padding:18,alignItems:'stretch',textAlign:'left',gap:10}}>
                    <div style={{display:'flex',justifyContent:'space-between',alignItems:'center'}}><strong style={{fontSize:18,color:'#1a365d'}}>GATE {year}</strong><span style={{fontSize:11,color:'#526d83'}}>{ready.length}/{source.length} playable</span></div>
                    {names.map(name => {
                      const qs = ready.filter(q => (q.session || 'Single paper') === name);
                      const count = source.filter(q => (q.session || 'Single paper') === name).length;
                      const marks = qs.reduce((n,q)=>n+q.marks,0);
                      const fullPaper = qs.length === 65 && marks === 100;
                      return <div key={name} style={{display:'flex',flexDirection:'column',gap:7,borderTop:'1px solid #e2e8f0',paddingTop:10}}>
                        <div style={{fontSize:12,fontWeight:700,color:'#294861'}}>{name}</div>
                        <div style={{fontSize:12,color:'#677b8f'}}>{qs.length}/{count} questions · {marks} playable marks</div>
                        <button type="button" className="preset-btn" disabled={!qs.length} onClick={() => handleLaunchYearExam(year,name)} style={{width:'100%',opacity:qs.length?1:0.55,cursor:qs.length?'pointer':'not-allowed'}}>
                          {fullPaper ? 'Attempt complete paper' : qs.length ? 'Attempt partial PYQ drill' : 'Awaiting question verification'}
                        </button>
                      </div>;
                    })}
                  </div>
                );
              })}
            </div>
          </div>
        )}

        {/* Bookmarks & History */}
        {activeTab === 'history' && (
          <div>
            <div className="section-head">
              <div>
                <h2 className="section-head-title">Bookmarked Questions & Revision</h2>
                <div className="section-head-desc">
                  Review tricky questions you marked during your practice sessions
                </div>
              </div>
            </div>

            {bookmarks.length === 0 ? (
              <div style={{ background: '#ffffff', padding: '36px', textAlign: 'center', borderRadius: '8px', border: '1px solid #e2e8f0', marginBottom: '32px' }}>
                <BookmarkCheck size={42} color="#a0aec0" style={{ margin: '0 auto 12px' }} />
                <h3 style={{ color: '#2d3748', marginBottom: '6px' }}>No Bookmarks Saved Yet</h3>
                <p style={{ fontSize: '13px', color: '#718096', maxWidth: '400px', margin: '0 auto' }}>
                  While practicing questions in the CBT portal, click the <strong>Bookmark</strong> button on any challenging question to review it here.
                </p>
              </div>
            ) : (
              <div style={{ marginBottom: '32px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '16px' }}>
                  <span style={{ fontSize: '14px', fontWeight: 600, color: '#4a5568' }}>
                    {bookmarks.length} Questions in your personal revision list
                  </span>
                  <button
                    type="button"
                    className="btn-start-test"
                    onClick={handleLaunchBookmarks}
                  >
                    <Zap size={16} /> Practice All Bookmarked Questions
                  </button>
                </div>

                <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
                  {allQuestions.filter(q => bookmarks.includes(q.id)).map((q, idx) => (
                    <div 
                      key={q.id} 
                      style={{ background: '#ffffff', padding: '14px 18px', borderRadius: '8px', border: '1px solid #e2e8f0', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}
                    >
                      <div>
                        <div style={{ fontWeight: 700, color: '#1a365d' }}>
                          #{idx + 1} | GATE {q.year} (Q.{q.qn}) - {q.subject}
                        </div>
                        <div style={{ fontSize: '12px', color: '#718096' }}>
                          Topic: {q.topic} • Type: {q.type} • Marks: {q.marks}
                        </div>
                      </div>
                      <span style={{ fontSize: '12px', fontWeight: 700, color: '#38a169', background: '#f0fff4', padding: '4px 8px', borderRadius: '4px' }}>
                        Answer: {q.answer}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Recent History */}
            <div className="section-head">
              <div>
                <h2 className="section-head-title">Practice Test History ({history.length})</h2>
                <div className="section-head-desc">Your past completed CBT practice sessions</div>
              </div>
            </div>

            {history.length === 0 ? (
              <div style={{ background: '#ffffff', padding: '24px', textAlign: 'center', borderRadius: '8px', border: '1px solid #e2e8f0' }}>
                <p style={{ fontSize: '13px', color: '#718096' }}>No completed tests yet. Start a test to record your history!</p>
              </div>
            ) : (
              <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
                {history.map(item => (
                  <div key={item.id} style={{ background: '#ffffff', padding: '12px 18px', borderRadius: '6px', border: '1px solid #e2e8f0', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <div>
                      <strong style={{ color: '#1a365d', fontSize: '14px' }}>{item.title}</strong>
                      <div style={{ fontSize: '12px', color: '#718096' }}>{item.questionCount} questions{Number.isFinite(item.score) ? ` · ${item.score}/${item.maxMarks} marks · ${item.accuracy}% accuracy` : ' · legacy attempt (score unavailable)'}</div>
                    </div>
                    <span style={{ fontSize: '12px', color: '#718096', fontWeight: 600 }}>{item.date}</span>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </main>
    </div>
  );
}
