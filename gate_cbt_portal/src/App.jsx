import React, { useState, useEffect } from 'react';
import PracticeLaunchpad from './components/Launchpad/PracticeLaunchpad';
import CbtExamScreen from './components/Exam/CbtExamScreen';
import ResultDashboard from './components/Results/ResultDashboard';
import questionsData from './data/questions.json';
import './styles/nta-portal.css';

export default function App() {
  const [currentScreen, setCurrentScreen] = useState('launchpad'); // 'launchpad' | 'exam' | 'results'
  const [testConfig, setTestConfig] = useState(null);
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
    setTestConfig(config);
    setCurrentScreen('exam');
  };

  // Test completed / submitted
  const handleCompleteTest = (results) => {
    setTestResults(results);
    setHistory(prev => [
      {
        id: Date.now(),
        title: results.title,
        date: new Date().toLocaleDateString(),
        questionCount: results.questions.length
      },
      ...prev.slice(0, 19) // keep last 20 tests
    ]);
    setCurrentScreen('results');
  };

  // Return to launchpad
  const handleReturnToLaunchpad = () => {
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
          allQuestions={questionsData}
          onStartTest={handleStartTest}
          bookmarks={bookmarks}
          history={history}
        />
      )}

      {currentScreen === 'exam' && testConfig && (
        <CbtExamScreen
          config={testConfig}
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
