import React, { useState, useEffect } from 'react';
import PracticeLaunchpad from './components/Launchpad/PracticeLaunchpad';
import CbtExamScreen from './components/Exam/CbtExamScreen';
import ResultDashboard from './components/Results/ResultDashboard';
import questionsData from './data/questions.json';
import './styles/nta-portal.css';
import { partitionQuestions } from './examIntegrity.js';
import { gradePaper } from './scoring.js';
const {active: activeQuestions, quarantine: quarantinedQuestions} = partitionQuestions(questionsData);
const storageKey = 'gate_active_exam_v1';
function restoreExam(){try {const x=JSON.parse(localStorage.getItem(storageKey)); if(!x || !Array.isArray(x.config?.questions) || !x.config.questions.length)return null; const byId=new Map(activeQuestions.map(q=>[q.id,q])); const questions=x.config.questions.map(q=>byId.get(q.id)); if(questions.some(q=>!q))return null; return {...x,config:{...x.config,questions}};} catch{return null;}}
function clearExam(){try{localStorage.removeItem(storageKey);}catch{}}

export default function App() {
  const [restored] = useState(restoreExam);
  const [currentScreen, setCurrentScreen] = useState(restored ? 'exam' : 'launchpad'); // 'launchpad' | 'exam' | 'results'
  const [testConfig, setTestConfig] = useState(restored?.config || null);
  const [testResults, setTestResults] = useState(null);

  // Persistent Bookmarks via LocalStorage (100% Free)
  const [bookmarks, setBookmarks] = useState(() => {
    try {
      const saved = localStorage.getItem('gate_ec_bookmarks');
      return saved ? JSON.parse(saved) : [];
    } catch {
      return [];
    }
  });

  // Persistent Test History via LocalStorage (100% Free)
  const [history, setHistory] = useState(() => {
    try {
      const saved = localStorage.getItem('gate_ec_history');
      return saved ? JSON.parse(saved) : [];
    } catch {
      return [];
    }
  });

  useEffect(() => {
    try {
      localStorage.setItem('gate_ec_bookmarks', JSON.stringify(bookmarks));
    } catch (e) {
      console.error('Failed to save bookmarks', e);
    }
  }, [bookmarks]);

  useEffect(() => {
    try {
      localStorage.setItem('gate_ec_history', JSON.stringify(history));
    } catch (e) {
      console.error('Failed to save history', e);
    }
  }, [history]);

  const toggleBookmark = (qid) => {
    if (!qid) return;
    setBookmarks(prev => {
      if (prev.includes(qid)) {
        return prev.filter(id => id !== qid);
      } else {
        return [...prev, qid];
      }
    });
  };

  // Start test from launchpad
  const handleStartTest = (config) => {
    clearExam();
    setTestConfig({...config, deadline: config.isUntimed ? null : Date.now() + (config.durationMinutes || 60)*60000});
    setCurrentScreen('exam');
  };

  // Test completed / submitted
  const handleCompleteTest = (results) => {
    const graded = gradePaper(results.questions, results.userAnswers, results.questionStates);
    clearExam();
    setTestResults(results);
    setHistory(prev => [
      {
        id: Date.now(),
        title: results.title,
        date: new Date().toLocaleDateString(),
        questionCount: results.questions.length,
        score: graded.totalMarks,
        maxMarks: graded.maxMarks,
        accuracy: graded.accuracy,
        correct: graded.correctCount,
        wrong: graded.wrongCount,
        mta: graded.mtaCount
      },
      ...prev.slice(0, 19) // keep last 20 tests
    ]);
    setCurrentScreen('results');
  };

  // Return to launchpad
  const handleReturnToLaunchpad = () => {
    clearExam();
    setTestConfig(null);
    setTestResults(null);
    setCurrentScreen('launchpad');
  };

  // Re-attempt incorrect questions
  const handleReattemptIncorrect = (incorrectQuestions) => {
    setTestConfig({
      title: `Re-attempt: ${testResults?.title || 'Practice Test'}`,
      paperName: `Correction Sprint (${incorrectQuestions.length} Questions)`,
      questions: incorrectQuestions,
      isStudyMode: true,
      isUntimed: true,
      durationMinutes: null
    });
    setTestResults(null);
    setCurrentScreen('exam');
  };

  return (
    <div className="app-root">
      {currentScreen === 'launchpad' && (
        <PracticeLaunchpad
          allQuestions={activeQuestions}
          onStartTest={handleStartTest}
          bookmarks={bookmarks}
          history={history}
          indexedQuestions={questionsData}
          quarantined={quarantinedQuestions}
          onToggleBookmark={toggleBookmark}
        />
      )}

      {currentScreen === 'exam' && testConfig && (
        <CbtExamScreen
          config={testConfig}
          initialProgress={restored?.config === testConfig ? restored.progress : null}
          onPersist={progress => {try {localStorage.setItem(storageKey, JSON.stringify({config:testConfig,progress}));}catch(e){console.error('Exam recovery unavailable',e);}}}
          onCompleteTest={handleCompleteTest}
          onExitTest={handleReturnToLaunchpad}
          bookmarks={bookmarks}
          onToggleBookmark={toggleBookmark}
        />
      )}

      {currentScreen === 'results' && testResults && (
        <ResultDashboard
          testTitle={testResults.title}
          questions={testResults.questions}
          userAnswers={testResults.userAnswers}
          questionStates={testResults.questionStates}
          bookmarks={bookmarks}
          onToggleBookmark={toggleBookmark}
          onReturnToLaunchpad={handleReturnToLaunchpad}
          onReattemptIncorrect={handleReattemptIncorrect}
        />
      )}
    </div>
  );
}
