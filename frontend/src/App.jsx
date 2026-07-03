import { useEffect, useState } from 'react';
import './App.css';
const subjectSymbols = {
  math: ['+', '-', '÷', '×', '∫', '∑', 'π', '∞', '√'],
  cs: ['{ }', '< >', '()', '=>', 'import', 'def', 'var', 'if'],
  physics: ['E=mc²', 'F=ma', 'Ω', 'λ', 'θ', 'Δ', 'μ', 'c']
};

function SubjectBackground({ subject }) {
  const [symbols, setSymbols] = useState([]);
  useEffect(() => {
    const list = subjectSymbols[subject] || [];
    const anchors = [
      { t: 15, l: 15 },
      { t: 15, l: 85 },
      { t: 50, l: 50 },
      { t: 85, l: 15 },
      { t: 85, l: 85 }
    ];
    const generated = anchors.map(pos => ({
      text: list[Math.floor(Math.random() * list.length)],
      top: (pos.t + (Math.random() * 10 - 5)) + '%',
      left: (pos.l + (Math.random() * 10 - 5)) + '%',
      rotate: Math.random() * 60 - 30 + 'deg',
      scale: Math.random() * 0.5 + 0.8,
      opacity: Math.random() * 0.2 + 0.1
    }));
    setSymbols(generated);
  }, [subject]);

  if (!subject || !subjectSymbols[subject]) return null;

  return (
    <div style={{ position: 'absolute', top: 0, left: 0, width: '100%', height: '100%', overflow: 'hidden', pointerEvents: 'none', zIndex: 0, borderRadius: '16px' }}>
      {symbols.map((sym, i) => (
        <div key={i} style={{
          position: 'absolute',
          top: sym.top,
          left: sym.left,
          transform: `translate(-50%, -50%) rotate(${sym.rotate}) scale(${sym.scale})`,
          opacity: sym.opacity,
          fontSize: '24px',
          fontWeight: 'bold',
          color: subject === 'math' ? '#ec4899' : subject === 'cs' ? '#38bdf8' : '#a855f7',
          userSelect: 'none'
        }}>
          {sym.text}
        </div>
      ))}
    </div>
  );
}

function StudyTimerComponent({ onAction, action }) {
  const [timeLeft, setTimeLeft] = useState(25 * 60); // 25 minutes
  const [realTime, setRealTime] = useState(new Date().toLocaleTimeString());

  useEffect(() => {
    const interval = setInterval(() => {
      setRealTime(new Date().toLocaleTimeString());
      setTimeLeft(prev => {
        if (prev <= 1) {
          clearInterval(interval);
          // Play buzzer
          const audio = new Audio('https://actions.google.com/sounds/v1/alarms/alarm_clock.ogg');
          audio.play().catch(e => console.log('Audio play failed', e));
          return 0;
        }
        return prev - 1;
      });
    }, 1000);
    return () => clearInterval(interval);
  }, []);

  const minutes = Math.floor(timeLeft / 60);
  const seconds = timeLeft % 60;

  return (
    <div className="animate-fade-in" style={{ position: 'fixed', top: 0, left: 0, right: 0, bottom: 0, background: '#000000', zIndex: 9999, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: '40px' }}>
      <h1 style={{ fontSize: '6rem', margin: 0, fontWeight: '800', background: 'linear-gradient(to right, #f87171, #ef4444)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
        {String(minutes).padStart(2, '0')}:{String(seconds).padStart(2, '0')}
      </h1>
      <h2 style={{ fontSize: '2rem', margin: 0, color: '#94a3b8' }}>
        Current Time: {realTime}
      </h2>
      <p style={{ color: '#64748b', fontSize: '1.2rem' }}>Focus! Distractions are disabled.</p>
      <button 
        onClick={() => onAction(action)}
        style={{
          padding: '16px 32px',
          borderRadius: '12px',
          background: 'rgba(255,255,255,0.1)',
          color: 'white',
          border: '1px solid rgba(255,255,255,0.2)',
          fontSize: '1.2rem',
          cursor: 'pointer',
          transition: 'all 0.2s ease'
        }}
        onMouseEnter={(e) => { e.target.style.background = 'rgba(255,255,255,0.2)'; e.target.style.transform = 'translateY(-2px)'; }}
        onMouseLeave={(e) => { e.target.style.background = 'rgba(255,255,255,0.1)'; e.target.style.transform = 'translateY(0)'; }}
      >
        Exit Study Mode
      </button>
    </div>
  );
}

function A2UIComponent({ id, componentsMap, onAction, state, setState, overrideText, overrideColor }) {
  const comp = componentsMap[id];
  if (!comp) return null;

  if (comp.component === 'Text') {
    const textToRender = overrideText !== undefined ? overrideText : comp.text;
    if (comp.variant === 'h1') return <h1 style={{ color: overrideColor || '#f8fafc', fontSize: '2.5rem', fontWeight: '800', marginBottom: '24px', background: 'linear-gradient(to right, #7dd3fc, #c084fc)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent', textShadow: '0 0 20px rgba(125, 211, 252, 0.4)' }}>{textToRender}</h1>;
    if (comp.variant === 'h2') return <h2 style={{ color: overrideColor || '#e2e8f0', fontSize: '1.5rem', fontWeight: '600', marginBottom: '16px', borderBottom: '1px solid rgba(255,255,255,0.05)', paddingBottom: '8px', textShadow: '0 0 10px rgba(226, 232, 240, 0.2)' }}>{textToRender}</h2>;
    if (comp.variant === 'h3') return <h3 style={{ marginTop: 0, color: overrideColor || '#f1f5f9', fontSize: '1.2rem', fontWeight: '500' }}>{textToRender}</h3>;
    return <p style={{ margin: 0, color: overrideColor || '#94a3b8', lineHeight: '1.5', transition: 'color 0.2s ease' }}>{textToRender}</p>;
  }

  if (comp.component === 'SidebarLayout') {
    return (
      <div className="animate-fade-in" style={{ display: 'grid', gridTemplateColumns: '300px 1fr', gap: '32px', width: '100%', minHeight: '80vh' }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '20px', borderRight: '1px solid rgba(255,255,255,0.1)', paddingRight: '20px' }}>
          {comp.sidebar && <A2UIComponent id={comp.sidebar} componentsMap={componentsMap} onAction={onAction} state={state} setState={setState} />}
        </div>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
          {comp.main && <A2UIComponent id={comp.main} componentsMap={componentsMap} onAction={onAction} state={state} setState={setState} />}
        </div>
      </div>
    );
  }

  if (comp.component === 'Column') {
    return (
      <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
        {comp.children?.map(childId => (
          <A2UIComponent key={childId} id={childId} componentsMap={componentsMap} onAction={onAction} state={state} setState={setState} />
        ))}
      </div>
    );
  }

  if (comp.component === 'Row') {
    return (
      <div 
        className="animate-fade-in"
        style={{ 
          display: 'flex', 
          flexDirection: 'row', 
          gap: '12px',
          alignItems: 'center',
          justifyContent: comp.justifyContent || 'flex-start',
          flexWrap: 'wrap',
          marginBottom: '24px'
        }}
      >
        {comp.children && comp.children.map(childId => (
          <A2UIComponent key={childId} id={childId} componentsMap={componentsMap} onAction={onAction} state={state} setState={setState} />
        ))}
      </div>
    );
  }

  if (comp.component === 'Grid') {
    return (
      <div 
        className="animate-fade-in"
        style={{ 
          display: 'grid', 
          gridTemplateColumns: `repeat(${comp.columns || 1}, 1fr)`, 
          gap: '16px',
          width: '100%',
          padding: '16px 0'
        }}
      >
        {comp.children && comp.children.map(childId => (
          <A2UIComponent key={childId} id={childId} componentsMap={componentsMap} onAction={onAction} state={state} setState={setState} />
        ))}
      </div>
    );
  }

  if (comp.component === 'Select') {
    return (
      <select 
        value={state[id] || comp.defaultValue || ''}
        onChange={(e) => {
          const newState = {...state, [id]: e.target.value};
          setState(newState);
          if (comp.action) {
            onAction(comp.action, newState);
          }
        }}
        style={{ 
          padding: '12px 16px', 
          borderRadius: '8px', 
          border: '1px solid rgba(255, 255, 255, 0.1)', 
          background: 'rgba(0, 0, 0, 0.2)',
          color: '#f8fafc',
          fontSize: '16px',
          outline: 'none'
        }}
      >
        {comp.options?.map(opt => (
          <option key={opt.value} value={opt.value} style={{background: '#0f172a', color: '#f8fafc'}}>
            {opt.label}
          </option>
        ))}
        {comp.optionGroups?.map(group => (
          <optgroup key={group.label} label={group.label} style={{background: '#0f172a', color: '#f8fafc', fontWeight: 'bold'}}>
            {group.options.map(opt => (
              <option key={opt.value} value={opt.value}>
                {opt.label}
              </option>
            ))}
          </optgroup>
        ))}
      </select>
    );
  }

  if (comp.component === 'TextField') {
    return (
      <input 
        type="text" 
        placeholder={comp.placeholder} 
        value={state[id] || ''}
        onChange={(e) => setState({...state, [id]: e.target.value})}
        style={{ 
          padding: '12px 16px', 
          borderRadius: '8px', 
          border: '1px solid rgba(255, 255, 255, 0.1)', 
          background: 'rgba(0, 0, 0, 0.2)',
          color: '#f8fafc',
          flex: 1, 
          fontSize: '16px',
          outline: 'none',
          transition: 'all 0.3s ease'
        }}
        onFocus={(e) => e.target.style.border = '1px solid #60a5fa'}
        onBlur={(e) => e.target.style.border = '1px solid rgba(255, 255, 255, 0.1)'}
      />
    );
  }

  if (comp.component === 'StudyTimer') {
    return <StudyTimerComponent onAction={onAction} action={comp.action} />;
  }

  if (comp.component === 'Button') {
    const isAnimating = state?.animatingTasks?.includes(comp.action?.event?.id);
    const isCompleted = comp.cssClass === 'task-completed' || isAnimating;
    const finalCssClass = isAnimating ? 'task-completed' : (comp.cssClass || '');
    
    let childOverrideText = undefined;
    let childOverrideColor = undefined;
    if (isAnimating && componentsMap[comp.child]?.component === 'Text') {
       const originalText = componentsMap[comp.child].text;
       if (originalText.startsWith('⬜')) {
           childOverrideText = originalText.replace('⬜', '✅');
           childOverrideColor = '#22c55e';
       }
    }

    return (
      <button 
        className={`btn-neon ${finalCssClass}`}
        onClick={() => onAction(comp.action)}
        style={{ 
          padding: isCompleted ? '0' : '12px 24px', 
          borderRadius: '8px',
          fontSize: '16px', 
          fontWeight: '600',
          cursor: 'pointer'
        }}
      >
        <A2UIComponent id={comp.child} componentsMap={componentsMap} onAction={onAction} state={state} setState={setState} overrideText={childOverrideText} overrideColor={childOverrideColor} />
      </button>
    );
  }

  if (comp.component === 'Card') {
    return (
      <div 
      className={`glass-card animate-fade-in ${comp.subjectTag ? 'bg-' + comp.subjectTag : ''}`}
      style={{ 
        position: 'relative',
        borderRadius: '16px', 
        overflow: 'hidden'
      }}
      >
        <SubjectBackground subject={comp.subjectTag} />
        <div style={{ position: 'relative', zIndex: 1, padding: '24px', display: 'flex', flexDirection: 'column', gap: '12px' }}>
          {comp.children?.map(childId => (
            <A2UIComponent key={childId} id={childId} componentsMap={componentsMap} onAction={onAction} state={state} setState={setState} />
          ))}
        </div>
      </div>
    );
  }

  return <div style={{color: '#ef4444'}}>Unknown component: {comp.component}</div>;
}

function App() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [uiState, setUiState] = useState({});

  const fetchDashboard = (currentState = null) => {
    fetch('http://127.0.0.1:8000/api/dashboard', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(currentState || uiState)
    })
      .then(res => res.json())
      .then(json => {
        if (json.updateComponents) {
          setData(json.updateComponents);
        }
        setLoading(false);
      })
      .catch(err => {
        console.error(err);
        setLoading(false);
      });
  };

  useEffect(() => {
    fetchDashboard({});
  }, []);

  const handleAction = (action, newState = null) => {
    const currentState = newState || uiState;
    if (action?.event?.name === 'refresh') {
      fetchDashboard(currentState);
      return;
    }
    
    if (action?.event?.name === 'toggle_view') {
      const newMode = currentState['view_mode'] === 'month' ? 'week' : 'month';
      const updatedState = {...currentState, 'view_mode': newMode};
      setUiState(updatedState);
      fetchDashboard(updatedState);
      return;
    }
    
    if (action?.event?.name === 'toggle_syllabus') {
      const newSyllabus = currentState['show_syllabus'] === 'true' ? 'false' : 'true';
      const updatedState = {...currentState, 'show_syllabus': newSyllabus};
      setUiState(updatedState);
      fetchDashboard(updatedState);
      return;
    }

    if (action?.event?.name === 'toggle_study') {
      const isStudyMode = currentState['study_mode'] === 'true';
      const newState = {...currentState, 'study_mode': isStudyMode ? 'false' : 'true'};
      setUiState(newState);
      fetchDashboard(newState);
      return;
    }

    if (action?.event?.name === 'toggle_task') {
      const taskId = action.event.id;
      
      const currentAnimating = currentState['animatingTasks'] || [];
      const updatedState = {...currentState, 'animatingTasks': [...currentAnimating, taskId]};
      setUiState(updatedState);
      
      setTimeout(() => {
        fetch('http://localhost:8000/api/task', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ intent: 'toggle task status', tool: 'toggle_task', kwargs: { id: taskId } })
        })
        .then(res => res.json())
        .then(() => fetchDashboard(updatedState))
        .catch(err => console.error("Error toggling task", err));
      }, 1200);
      
      return;
    }

    if (action?.event?.name === 'add_grade') {
      const subject = currentState['new_grade_subject'];
      const credits = currentState['new_grade_credits'];
      const grade_point = currentState['new_grade_points'];
      if (!subject || !credits || !grade_point) return;
      
      fetch('http://127.0.0.1:8000/api/task', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ intent: 'add a new grade from the UI', tool: 'add_grade', kwargs: { subject, credits, grade_point } })
      })
      .then(res => res.json())
      .then(() => {
        const nextState = {...currentState, 'new_grade_subject': '', 'new_grade_credits': '', 'new_grade_points': ''};
        setUiState(nextState);
        fetchDashboard(nextState);
      })
      .catch(err => console.error("Error adding grade", err));
      return;
    }

    if (action?.event?.name === 'add_task') {
      const taskTitle = currentState['new_task_input'];
      if (!taskTitle) return;
      
      fetch('http://127.0.0.1:8000/api/task', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ intent: 'add a new task from the UI', tool: 'add_task', kwargs: { title: taskTitle } })
      })
      .then(res => res.json())
      .then(() => {
        setUiState({...currentState, 'new_task_input': ''});
        fetchDashboard({...currentState, 'new_task_input': ''});
      })
      .catch(err => console.error("Error adding task", err));
    }

    if (action?.event?.name === 'add_event') {
      const title = currentState['new_event_input'];
      const month = currentState['month_select'] || '06';
      const year = currentState['year_select'] || '2026';
      const day = currentState['new_event_date'] || '01';
      if (!title) return;
      
      const startTime = `${year}-${month}-${day.padStart(2, '0')}T09:00:00`;
      const endTime = `${year}-${month}-${day.padStart(2, '0')}T10:00:00`;

      fetch('http://127.0.0.1:8000/api/task', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ intent: 'add a new event from the UI', tool: 'schedule_event', kwargs: { title: title, start_time: startTime, end_time: endTime } })
      })
      .then(res => res.json())
      .then(() => {
        setUiState({...currentState, 'new_event_input': ''});
        fetchDashboard({...currentState, 'new_event_input': ''});
      })
      .catch(err => console.error("Error adding event", err));
    }
  };

  if (loading) return <div style={{padding: '40px', fontSize: '20px', color: '#f8fafc', background: '#0f172a', minHeight: '100vh'}}>Loading Concierge Dashboard...</div>;
  if (!data) return <div style={{padding: '40px', color: '#ef4444', background: '#0f172a', minHeight: '100vh'}}>Error loading dashboard. Ensure `python backend/server.py` is running on port 8000.</div>;

  const componentsMap = {};
  data.components.forEach(c => {
    componentsMap[c.id] = c;
  });

  return (
    <>
      <div className="ambient-glow blue"></div>
      <div className="ambient-glow purple"></div>
      <div style={{ 
        minHeight: '100vh', 
        padding: '40px 20px',
        margin: 0,
        fontFamily: '"Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif',
        color: '#f8fafc',
        boxSizing: 'border-box',
        position: 'relative',
        zIndex: 1
      }}>
        <div style={{ 
          width: '100%', 
          maxWidth: '1400px',
          margin: '0 auto', 
          padding: '40px', 
          backgroundColor: 'rgba(255, 255, 255, 0.02)',
          backdropFilter: 'blur(24px)',
          WebkitBackdropFilter: 'blur(24px)',
          borderRadius: '24px', 
          border: '1px solid rgba(255,255,255,0.05)',
          boxShadow: '0 25px 50px -12px rgba(0, 0, 0, 0.7)'
        }}>
          <A2UIComponent id="root" componentsMap={componentsMap} onAction={handleAction} state={uiState} setState={setUiState} />
        </div>
      </div>
    </>
  );
}

export default App;
