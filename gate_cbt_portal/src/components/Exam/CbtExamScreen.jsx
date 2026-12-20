import React, { useState, useEffect, useMemo, useCallback, useRef } from 'react';
import ExamHeader from '../Header/ExamHeader';
import SectionNav from '../Header/SectionNav';
import QuestionView from '../Question/QuestionView';
import QuestionPalette from '../Palette/QuestionPalette';
import ExamFooter from '../Footer/ExamFooter';
import VirtualCalculator from '../Modals/VirtualCalculator';
import QuestionPaperModal from '../Modals/QuestionPaperModal';
import InstructionsModal from '../Modals/InstructionsModal';
import SubmitSummaryModal from '../Modals/SubmitSummaryModal';

export default function CbtExamScreen({
  config,
  initialProgress,
  onPersist,
  onCompleteTest,
  onExitTest,
  bookmarks = [],
  onToggleBookmark
}) {
  const { title, paperName, questions, isStudyMode, isUntimed, durationMinutes } = config;

  // Question navigation & answers state
  const [currentIndex, setCurrentIndex] = useState(() => Math.max(0, Math.min(questions.length-1, initialProgress?.currentIndex || 0)));
  const [userAnswers, setUserAnswers] = useState(initialProgress?.userAnswers || {});
  const [questionStates, setQuestionStates] = useState(() => {
    if(initialProgress?.questionStates) return initialProgress.questionStates;
    const init = {};
    questions.forEach((_, idx) => {
      init[idx] = idx === 0 ? 'not-answered' : 'not-visited';
    });
    return init;
  });

  // Study mode solution toggle
  const [showSolution, setShowSolution] = useState(false);

  // Modals state
  const [isCalcOpen, setIsCalcOpen] = useState(false);
  const [isPaperOpen, setIsPaperOpen] = useState(false);
  const [isInstructionsOpen, setIsInstructionsOpen] = useState(false);
  const [isSubmitModalOpen, setIsSubmitModalOpen] = useState(false);

  // Timer state
  const totalSeconds = useMemo(() => {
    return isUntimed ? 0 : (durationMinutes || 60) * 60;
  }, [isUntimed, durationMinutes]);

  const [deadline] = useState(() => config.deadline || Date.now() + totalSeconds*1000);
  const [timeLeft, setTimeLeft] = useState(() => isUntimed ? 0 : Math.max(0, Math.ceil((deadline-Date.now())/1000)));
  const submitted = useRef(false);
  useEffect(() => {if(!submitted.current) onPersist?.({currentIndex,userAnswers,questionStates});}, [currentIndex,userAnswers,questionStates,onPersist]);

  // Synchronized refs to avoid stale closure state-loss during auto-submit
  const userAnswersRef = useRef(userAnswers);
  const questionStatesRef = useRef(questionStates);
  const timeLeftRef = useRef(timeLeft);

  useEffect(() => {
    userAnswersRef.current = userAnswers;
  }, [userAnswers]);

  useEffect(() => {
    questionStatesRef.current = questionStates;
  }, [questionStates]);

  useEffect(() => {
    timeLeftRef.current = timeLeft;
  }, [timeLeft]);

  const doSubmit = useCallback(() => {
    if(submitted.current) return;
    submitted.current = true;
    setIsSubmitModalOpen(false);
    onCompleteTest({
      title,
      questions,
      userAnswers: userAnswersRef.current,
      questionStates: questionStatesRef.current,
      timeTakenSeconds: totalSeconds - timeLeftRef.current
    });
  }, [title, questions, totalSeconds, onCompleteTest]);

  const doSubmitRef = useRef(doSubmit);
  useEffect(() => {
    doSubmitRef.current = doSubmit;
  }, [doSubmit]);

  // Countdown timer effect with zero stale-state capture
  useEffect(() => {
    if (isUntimed) return;
    const tick = () => {
      const remaining = Math.max(0, Math.ceil((deadline-Date.now())/1000));
      timeLeftRef.current = remaining;
      setTimeLeft(remaining);
      if (remaining === 0) doSubmitRef.current();
    };
    tick();
    const timer = setInterval(tick, 1000);
    return () => clearInterval(timer);
  }, [isUntimed, deadline]);

  // Current question data
  const currentQuestion = questions[currentIndex];
  const currentAnswer = userAnswers[currentIndex];
  const hasAnswer = currentAnswer !== undefined && currentAnswer !== null && currentAnswer !== '' && (!Array.isArray(currentAnswer) || currentAnswer.length > 0);

  // Mark previous question state when switching
  const visitQuestion = useCallback((targetIdx) => {
    setQuestionStates(prev => {
      const next = { ...prev };
      // If target question was not visited, it becomes not-answered now that we visit it
      if (next[targetIdx] === 'not-visited') {
        next[targetIdx] = 'not-answered';
      }
      return next;
    });
    setCurrentIndex(targetIdx);
    setShowSolution(false);
  }, []);

  // Answer change handler
  const handleAnswerChange = useCallback((val) => {
    const filled = val !== undefined && val !== null && val !== '' && (!Array.isArray(val) || val.length > 0);
    setUserAnswers(prev => {
      const next = { ...prev, [currentIndex]: val };
      userAnswersRef.current = next; // Ensure immediate submit captures the latest response.
      return next;
    });
    setQuestionStates(prev => {
      const marked = ['marked', 'answered-marked'].includes(prev[currentIndex]);
      const next = { ...prev, [currentIndex]: marked ? (filled ? 'answered-marked' : 'marked') : (filled ? 'answered' : 'not-answered') };
      questionStatesRef.current = next;
      return next;
    });
  }, [currentIndex]);

  // 1. Save & Next action
  const handleSaveAndNext = useCallback(() => {
    setQuestionStates(prev => ({
      ...prev,
      [currentIndex]: hasAnswer ? 'answered' : 'not-answered'
    }));

    if (currentIndex < questions.length - 1) {
      visitQuestion(currentIndex + 1);
    }
  }, [currentIndex, hasAnswer, questions.length, visitQuestion]);

  // 2. Clear Response action
  const handleClearResponse = useCallback(() => {
    setUserAnswers(prev => {
      const updated = { ...prev };
      delete updated[currentIndex];
      userAnswersRef.current = updated;
      return updated;
    });

    setQuestionStates(prev => {
      const next = { ...prev, [currentIndex]: 'not-answered' };
      questionStatesRef.current = next;
      return next;
    });
  }, [currentIndex]);

  // 3. Mark for Review & Next action
  const handleMarkForReview = useCallback(() => {
    setQuestionStates(prev => ({
      ...prev,
      [currentIndex]: hasAnswer ? 'answered-marked' : 'marked'
    }));

    if (currentIndex < questions.length - 1) {
      visitQuestion(currentIndex + 1);
    }
  }, [currentIndex, hasAnswer, questions.length, visitQuestion]);

  // Navigation Previous / Next
  const handlePrev = useCallback(() => {
    if (currentIndex > 0) {
      visitQuestion(currentIndex - 1);
    }
  }, [currentIndex, visitQuestion]);

  const handleNext = useCallback(() => {
    if (currentIndex < questions.length - 1) {
      visitQuestion(currentIndex + 1);
    }
  }, [currentIndex, questions.length, visitQuestion]);

  // Keyboard Shortcuts for Rapid Practice
  useEffect(() => {
    const handleKeyDown = (e) => {
      if (['INPUT', 'TEXTAREA', 'SELECT'].includes(e.target?.tagName) || e.ctrlKey || e.metaKey || e.altKey || isSubmitModalOpen || isInstructionsOpen || isPaperOpen || isCalcOpen) {
        return;
      }
      const k = e.key.toUpperCase();
      if (['1', 'A'].includes(k) && currentQuestion?.type === 'MCQ') {
        handleAnswerChange('A');
      } else if (['2', 'B'].includes(k) && currentQuestion?.type === 'MCQ') {
        handleAnswerChange('B');
      } else if (['3', 'C'].includes(k) && currentQuestion?.type === 'MCQ') {
        handleAnswerChange('C');
      } else if (['4', 'D'].includes(k) && currentQuestion?.type === 'MCQ') {
        handleAnswerChange('D');
      } else if (e.key === 'Enter') {
        e.preventDefault();
        handleSaveAndNext();
      } else if (k === 'M') {
        e.preventDefault();
        handleMarkForReview();
      } else if (k === 'C' && !isCalcOpen) {
        handleClearResponse();
      } else if (e.key === 'ArrowLeft') {
        handlePrev();
      } else if (e.key === 'ArrowRight') {
        handleNext();
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [currentQuestion?.type, isSubmitModalOpen, isInstructionsOpen, isPaperOpen, isCalcOpen, handleAnswerChange, handleSaveAndNext, handleMarkForReview, handleClearResponse, handlePrev, handleNext]);

  // Live Summary calculation
  const summary = useMemo(() => {
    let answered = 0;
    let notAnswered = 0;
    let notVisited = 0;
    let marked = 0;
    let answeredAndMarked = 0;

    questions.forEach((_, idx) => {
      const st = questionStates[idx] || 'not-visited';
      if (st === 'answered') answered++;
      else if (st === 'not-answered') notAnswered++;
      else if (st === 'marked') marked++;
      else if (st === 'answered-marked') answeredAndMarked++;
      else notVisited++;
    });

    return {
      total: questions.length,
      answered,
      notAnswered,
      notVisited,
      marked,
      answeredAndMarked
    };
  }, [questions, questionStates]);

  // Submit test confirmation
  const handleSubmitTestFinal = () => {
    doSubmit();
  };

  // Group sections (e.g. by Subject)
  const sections = useMemo(() => {
    const setMap = new Map();
    questions.forEach(q => {
      const s = q.subject || "General";
      setMap.set(s, (setMap.get(s) || 0) + 1);
    });
    return Array.from(setMap.entries()).map(([name, count]) => ({
      id: name,
      name,
      count
    }));
  }, [questions]);

  const activeSection = currentQuestion?.subject || sections[0]?.id;

  const handleSelectSection = (secId) => {
    const firstIdx = questions.findIndex(q => q.subject === secId);
    if (firstIdx !== -1) {
      visitQuestion(firstIdx);
    }
  };

  return (
    <div className="cbt-container">
      {/* Top Header */}
      <ExamHeader
        title={title}
        paperName={paperName}
        timeLeft={timeLeft}
        isUntimed={isUntimed}
        onToggleCalculator={() => setIsCalcOpen(prev => !prev)}
        onExit={onExitTest}
      />

      {/* Section Nav Bar */}
      <SectionNav
        sections={sections}
        activeSection={activeSection}
        onSelectSection={handleSelectSection}
        currentQuestion={currentQuestion}
      />

      {/* Main Workspace (Left: Question Area | Right: Palette Sidebar) */}
      <div className="cbt-main">
        <QuestionView
          question={currentQuestion}
          questionNumber={currentIndex + 1}
          totalQuestions={questions.length}
          currentAnswer={currentAnswer}
          onAnswerChange={handleAnswerChange}
          isStudyMode={isStudyMode}
          showSolution={showSolution}
          onToggleSolution={() => setShowSolution(prev => !prev)}
          isBookmarked={bookmarks.includes(currentQuestion?.id)}
          onToggleBookmark={() => onToggleBookmark(currentQuestion?.id)}
        />

        <QuestionPalette
          questions={questions}
          currentIndex={currentIndex}
          questionStates={questionStates}
          onSelectQuestion={visitQuestion}
          onOpenQuestionPaper={() => setIsPaperOpen(true)}
          onOpenInstructions={() => setIsInstructionsOpen(true)}
          onSubmitTest={() => setIsSubmitModalOpen(true)}
          summary={summary}
        />
      </div>

      {/* Bottom Action Bar */}
      <ExamFooter
        onSaveAndNext={handleSaveAndNext}
        onClearResponse={handleClearResponse}
        onMarkForReview={handleMarkForReview}
        onPrev={handlePrev}
        onNext={handleNext}
        canPrev={currentIndex > 0}
        canNext={currentIndex < questions.length - 1}
        hasAnswer={hasAnswer}
      />

      {/* Modals */}
      <VirtualCalculator 
        isOpen={isCalcOpen}
        onClose={() => setIsCalcOpen(false)}
      />

      <QuestionPaperModal
        isOpen={isPaperOpen}
        onClose={() => setIsPaperOpen(false)}
        questions={questions}
      />

      <InstructionsModal
        isOpen={isInstructionsOpen}
        onClose={() => setIsInstructionsOpen(false)}
      />

      <SubmitSummaryModal
        isOpen={isSubmitModalOpen}
        onClose={() => setIsSubmitModalOpen(false)}
        onConfirm={handleSubmitTestFinal}
        summary={summary}
        isStudyMode={isStudyMode}
      />
    </div>
  );
}
