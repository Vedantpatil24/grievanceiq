import React, { useState, useEffect, useRef } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { X, Send, Sparkles } from 'lucide-react';

export default function NovaAssistant() {
  const navigate = useNavigate();
  const location = useLocation();
  const botRef = useRef(null);

  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([
    {
      sender: 'nova',
      text: "Namaste! I am Nova, your GrievanceIQ AI Co-Pilot. Say hi, describe a banking issue (even in Hinglish), ask for live bank stats, or enter a token like GRV-2026-00001."
    }
  ]);
  const [input, setInput] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const [isHovered, setIsHovered] = useState(false);
  const [hopActive, setHopActive] = useState(false);
  const [emotion, setEmotion] = useState('happy'); // happy | excited | wink | thinking | empathetic | love | curious
  const [poseIdx, setPoseIdx] = useState(0);
  const [isBlinking, setIsBlinking] = useState(false);
  const [look, setLook] = useState({ x: 0, y: 0, tilt: 0 });

  // Track cursor anywhere on screen so Nova's eyes & head follow naturally
  useEffect(() => {
    const onMove = (e) => {
      if (!botRef.current) return;
      const rect = botRef.current.getBoundingClientRect();
      const cx = rect.left + rect.width / 2;
      const cy = rect.top + rect.height / 2;
      const dx = e.clientX - cx;
      const dy = e.clientY - cy;
      const dist = Math.hypot(dx, dy) || 1;
      const clamped = Math.min(dist, 420) / 420;
      setLook({
        x: (dx / dist) * 3.4 * clamped,
        y: (dy / dist) * 2.4 * clamped,
        tilt: Math.max(-9, Math.min(9, (dx / 300) * 7))
      });
    };
    window.addEventListener('mousemove', onMove, { passive: true });
    return () => window.removeEventListener('mousemove', onMove);
  }, []);

  // Periodic natural blink + idle pose cycling
  useEffect(() => {
    const poseTimer = setInterval(() => {
      setPoseIdx(p => (p + 1) % 6);
    }, 1600);
    const blinkTimer = setInterval(() => {
      setIsBlinking(true);
      setTimeout(() => setIsBlinking(false), 160);
    }, 3400);
    return () => { clearInterval(poseTimer); clearInterval(blinkTimer); };
  }, []);

  const handleBotClick = (e) => {
    e.stopPropagation();
    setHopActive(true);
    setEmotion('excited');
    setTimeout(() => setHopActive(false), 650);
    setIsOpen(prev => !prev);
  };

  const handleSend = async (textToSend) => {
    const query = (textToSend || input).trim();
    if (!query) return;

    const newMsgs = [...messages, { sender: 'user', text: query }];
    setMessages(newMsgs);
    if (!textToSend) setInput('');
    setIsTyping(true);
    setEmotion('thinking');

    try {
      const authToken = (typeof sessionStorage !== 'undefined' && sessionStorage.getItem('grievanceiq_token')) || (typeof localStorage !== 'undefined' && localStorage.getItem('grievanceiq_token'));
      const headers = { 'Content-Type': 'application/json' };
      if (authToken) headers['Authorization'] = `Bearer ${authToken}`;
      const res = await fetch('/api/ai/assistant-chat', {
        method: 'POST',
        credentials: 'include',
        headers,
        body: JSON.stringify({
          query,
          history: newMsgs.slice(-6),
          current_page: location.pathname
        })
      });
      if (!res.ok) throw new Error('API failed');
      const data = await res.json();
      setEmotion(data.emotion || 'happy');
      setMessages([...newMsgs, {
        sender: 'nova',
        text: data.reply || "I am processing your grievance inquiry.",
        actions: Array.isArray(data.actions) ? data.actions : []
      }]);
    } catch {
      setEmotion('empathetic');
      setMessages([...newMsgs, {
        sender: 'nova',
        text: "I'm having trouble reaching the server right now, but you can still file or track a grievance using the buttons below.",
        actions: [{ label: "Submit Complaint", path: "/submit" }, { label: "Track Ticket", path: "/track" }]
      }]);
    } finally {
      setIsTyping(false);
    }
  };

  // Determine live expression & body pose from interaction + emotion
  const activeEmotion = isTyping ? 'thinking' : (isHovered ? 'excited' : emotion);
  const idlePoses = ['wave', 'curious', 'thumbsup', 'wave', 'shrug', 'point'];
  const activePose = isTyping
    ? 'think'
    : isHovered
      ? 'wave'
      : activeEmotion === 'love'
        ? 'thumbsup'
        : activeEmotion === 'empathetic'
          ? 'shrug'
          : idlePoses[poseIdx];

  // Arm rotations by pose
  const armAngles = {
    wave:     { left: -48, right: 18 },
    shrug:    { left: -55, right: 55 },
    think:    { left: -12, right: 115 },
    point:    { left: 72,  right: 14 },
    thumbsup: { left: -65, right: 16 },
    curious:  { left: -24, right: 24 },
  }[activePose] || { left: -25, right: 15 };

  const glowColor = activeEmotion === 'empathetic'
    ? '#fbbf24'
    : activeEmotion === 'love'
      ? '#f472b6'
      : activeEmotion === 'thinking'
        ? '#a78bfa'
        : '#38bdf8';

  const renderFace = () => {
    const lx = look.x;
    const ly = look.y;
    if (activeEmotion === 'thinking') {
      return (
        <g>
          <text x="50" y="45" textAnchor="middle" fill={glowColor} fontSize="14" fontWeight="800" fontFamily="sans-serif">?</text>
        </g>
      );
    }
    if (activeEmotion === 'excited') {
      return (
        <g stroke={glowColor} strokeWidth="2.4" strokeLinecap="round" fill="none">
          <path d="M35 34 L41 38 L35 42" />
          <path d="M65 34 L59 38 L65 42" />
          <path d="M43 45 Q50 51 57 45" />
        </g>
      );
    }
    if (activeEmotion === 'love') {
      return (
        <g fill={glowColor}>
          <path d="M38 35 c-2 -3 -6 -2 -6 2 c0 3 6 6 6 6 s6 -3 6 -6 c0 -4 -4 -5 -6 -2 z" />
          <path d="M62 35 c-2 -3 -6 -2 -6 2 c0 3 6 6 6 6 s6 -3 6 -6 c0 -4 -4 -5 -6 -2 z" />
          <path d="M43 46 Q50 51 57 46" stroke={glowColor} strokeWidth="2.2" strokeLinecap="round" fill="none" />
        </g>
      );
    }
    if (activeEmotion === 'wink') {
      return (
        <g>
          <path d="M34 38 Q39 34 44 38" stroke={glowColor} strokeWidth="2.4" strokeLinecap="round" fill="none" />
          <ellipse cx={61 + lx} cy={38 + ly} rx="4" ry="5" fill={glowColor} />
          <path d="M43 46 Q50 50 57 46" stroke={glowColor} strokeWidth="2.2" strokeLinecap="round" fill="none" />
        </g>
      );
    }
    if (activeEmotion === 'empathetic') {
      return (
        <g>
          <line x1="34" y1="32" x2="42" y2="30" stroke={glowColor} strokeWidth="2" strokeLinecap="round" />
          <line x1="66" y1="32" x2="58" y2="30" stroke={glowColor} strokeWidth="2" strokeLinecap="round" />
          <ellipse cx={39 + lx} cy={38 + ly} rx="4" ry="4.5" fill={glowColor} />
          <ellipse cx={61 + lx} cy={38 + ly} rx="4" ry="4.5" fill={glowColor} />
          <path d="M44 48 Q50 45 56 48" stroke={glowColor} strokeWidth="2" strokeLinecap="round" fill="none" />
        </g>
      );
    }
    // Default happy / curious with cursor-tracking eyes & natural blink
    return (
      <g>
        {isBlinking ? (
          <>
            <line x1="35" y1="38" x2="43" y2="38" stroke={glowColor} strokeWidth="2.4" strokeLinecap="round" />
            <line x1="57" y1="38" x2="65" y2="38" stroke={glowColor} strokeWidth="2.4" strokeLinecap="round" />
          </>
        ) : (
          <>
            <ellipse cx={39 + lx} cy={38 + ly} rx="4.2" ry="5.5" fill={glowColor} />
            <ellipse cx={61 + lx} cy={38 + ly} rx="4.2" ry="5.5" fill={glowColor} />
          </>
        )}
        <path d="M44 46 Q50 50 56 46" stroke={glowColor} strokeWidth="2.2" strokeLinecap="round" fill="none" />
      </g>
    );
  };

  return (
    <>
      <style>{`
        @keyframes novaFloat {
          0%, 100% { transform: translateY(0px); }
          50% { transform: translateY(-6px); }
        }
        @keyframes novaHop {
          0% { transform: translateY(0) scale(1); }
          35% { transform: translateY(-14px) scale(1.1) rotate(-6deg); }
          70% { transform: translateY(-4px) scale(1.04) rotate(5deg); }
          100% { transform: translateY(0) scale(1); }
        }
        .nova-float { animation: novaFloat 2.6s ease-in-out infinite; }
        .nova-hop { animation: novaHop 0.6s cubic-bezier(0.34, 1.56, 0.64, 1); }
      `}</style>

      {/* ── FLOATING EXPRESSIVE NOVA CO-PILOT ── */}
      <div
        ref={botRef}
        onClick={handleBotClick}
        onMouseEnter={() => setIsHovered(true)}
        onMouseLeave={() => setIsHovered(false)}
        style={{
          position: 'fixed',
          bottom: '18px',
          right: '22px',
          zIndex: 9999,
          cursor: 'pointer',
          display: 'flex',
          alignItems: 'center',
          gap: '8px',
          userSelect: 'none'
        }}
        title="Chat with Nova AI Co-Pilot"
      >
        {!isOpen && (
          <div style={{
            background: '#0f172a',
            color: '#ffffff',
            padding: '7px 13px',
            borderRadius: '20px',
            fontSize: '0.8rem',
            fontWeight: '600',
            boxShadow: '0 6px 16px rgba(0,0,0,0.22)',
            border: '1px solid rgba(56,189,248,0.35)',
            display: 'flex',
            alignItems: 'center',
            gap: '6px',
            transform: isHovered ? 'scale(1.05)' : 'scale(1)',
            transition: 'transform 0.2s ease'
          }}>
            <Sparkles size={14} color={glowColor} />
            <span>Ask <strong>Nova</strong></span>
          </div>
        )}

        <div className={hopActive ? 'nova-hop' : 'nova-float'} style={{ width: '68px', height: '78px' }}>
          <svg viewBox="0 0 100 112" width="68" height="78" style={{ overflow: 'visible', filter: 'drop-shadow(0 6px 10px rgba(15,23,42,0.25))' }}>
            {/* Floating ground shadow */}
            <ellipse cx="50" cy="106" rx="18" ry="4" fill="rgba(15,23,42,0.22)" />

            {/* Left Articulated Arm */}
            <g style={{ transformOrigin: '30px 66px', transform: `rotate(${armAngles.left}deg)`, transition: 'transform 0.35s cubic-bezier(0.34,1.56,0.64,1)' }}>
              <path d="M30 66 Q16 68 14 78" stroke="#0f172a" strokeWidth="7" strokeLinecap="round" fill="none" />
              <circle cx="14" cy="79" r="5" fill="#0f172a" />
              {activePose === 'thumbsup' && <line x1="14" y1="79" x2="14" y2="70" stroke="#0f172a" strokeWidth="3.5" strokeLinecap="round" />}
            </g>

            {/* Right Articulated Arm */}
            <g style={{ transformOrigin: '70px 66px', transform: `rotate(${armAngles.right}deg)`, transition: 'transform 0.35s cubic-bezier(0.34,1.56,0.64,1)' }}>
              <path d="M70 66 Q84 68 86 78" stroke="#0f172a" strokeWidth="7" strokeLinecap="round" fill="none" />
              <circle cx="86" cy="79" r="5" fill="#0f172a" />
            </g>

            {/* White Pod Torso + Glowing Chest Core */}
            <path d="M31 60 C31 58 69 58 69 60 C72 78 62 96 50 96 C38 96 28 78 31 60 Z" fill="#ffffff" stroke="#cbd5e1" strokeWidth="2" />
            <circle cx="50" cy="72" r="6" fill={glowColor} stroke="#0f172a" strokeWidth="2" />

            {/* Head Group (Tilts toward cursor!) */}
            <g style={{ transformOrigin: '50px 40px', transform: `rotate(${look.tilt}deg)`, transition: 'transform 0.25s ease-out' }}>
              {/* Ear Pods */}
              <rect x="17" y="30" width="6" height="17" rx="3" fill="#0f172a" />
              <rect x="77" y="30" width="6" height="17" rx="3" fill="#0f172a" />
              {/* White Rounded Helmet */}
              <rect x="21" y="16" width="58" height="44" rx="20" fill="#ffffff" stroke="#cbd5e1" strokeWidth="2" />
              {/* Dark Visor */}
              <rect x="27" y="23" width="46" height="30" rx="13" fill="#0f172a" />
              {/* Dynamic Expressions */}
              {renderFace()}
            </g>
          </svg>
        </div>
      </div>

      {/* ── CHAT MODAL ── */}
      {isOpen && (
        <div style={{
          position: 'fixed',
          bottom: '98px',
          right: '24px',
          width: '380px',
          maxHeight: '520px',
          background: '#ffffff',
          borderRadius: '16px',
          boxShadow: '0 12px 32px rgba(0,0,0,0.22)',
          border: '1px solid #e2e8f0',
          display: 'flex',
          flexDirection: 'column',
          zIndex: 9999,
          overflow: 'hidden'
        }} className="tab-pane-fade">
          <div style={{
            background: 'linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%)',
            color: '#ffffff',
            padding: '12px 16px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between'
          }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
              <div style={{ width: '10px', height: '10px', borderRadius: '50%', background: glowColor, boxShadow: `0 0 8px ${glowColor}` }} />
              <div>
                <div style={{ fontSize: '0.9rem', fontWeight: '700' }}>GrievanceIQ AI Co-Pilot</div>
                <div style={{ fontSize: '0.72rem', color: '#93c5fd' }}>Interactive RBI Triage Assistant</div>
              </div>
            </div>
            <button onClick={() => setIsOpen(false)} style={{ background: 'transparent', border: 'none', color: '#ffffff', cursor: 'pointer', display: 'flex', padding: '4px' }}>
              <X size={18} />
            </button>
          </div>

          <div style={{ padding: '14px', flex: 1, overflowY: 'auto', display: 'flex', flexDirection: 'column', gap: '10px', background: '#f8fafc', maxHeight: '340px' }}>
            {messages.map((m, idx) => (
              <div key={idx} style={{ display: 'flex', justifyContent: m.sender === 'user' ? 'flex-end' : 'flex-start' }}>
                <div style={{
                  maxWidth: '82%',
                  padding: '9px 13px',
                  borderRadius: m.sender === 'user' ? '14px 14px 2px 14px' : '14px 14px 14px 2px',
                  background: m.sender === 'user' ? '#1e40af' : '#ffffff',
                  color: m.sender === 'user' ? '#ffffff' : '#0f172a',
                  border: m.sender === 'user' ? 'none' : '1px solid #e2e8f0',
                  fontSize: '0.84rem',
                  lineHeight: '1.45',
                  boxShadow: '0 1px 2px rgba(0,0,0,0.05)',
                  wordBreak: 'break-word'
                }}>
                  {m.text}
                  {m.actions && m.actions.length > 0 && (
                    <div style={{ display: 'flex', flexWrap: 'wrap', gap: '6px', marginTop: '8px' }}>
                      {m.actions.map((act, aIdx) => (
                        <button
                          key={aIdx}
                          type="button"
                          onClick={() => { setIsOpen(false); navigate(act.path); }}
                          style={{ background: '#eff6ff', color: '#1e40af', border: '1px solid #bfdbfe', borderRadius: '14px', padding: '3px 10px', fontSize: '0.72rem', fontWeight: '700', cursor: 'pointer' }}
                        >
                          {act.label} →
                        </button>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            ))}

            {isTyping && (
              <div style={{ display: 'flex', justifyContent: 'flex-start' }}>
                <div style={{ padding: '7px 12px', borderRadius: '12px 12px 12px 2px', background: '#f1f5f9', color: '#64748b', fontSize: '0.78rem', fontStyle: 'italic' }}>
                  Nova is thinking...
                </div>
              </div>
            )}
          </div>

          <div style={{ padding: '10px 12px', borderTop: '1px solid #e2e8f0', background: '#ffffff', display: 'flex', gap: '8px', alignItems: 'center' }}>
            <input
              type="text"
              placeholder="Say hi, describe an issue, or enter token..."
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSend()}
              style={{ flex: 1, border: '1px solid #cbd5e1', borderRadius: '20px', padding: '8px 14px', fontSize: '0.84rem', outline: 'none' }}
            />
            <button
              onClick={() => handleSend()}
              disabled={isTyping || !input.trim()}
              style={{ background: '#1e40af', color: '#ffffff', border: 'none', borderRadius: '50%', width: '34px', height: '34px', display: 'flex', alignItems: 'center', justifyContent: 'center', cursor: 'pointer', opacity: (isTyping || !input.trim()) ? 0.6 : 1 }}
            >
              <Send size={15} />
            </button>
          </div>
        </div>
      )}
    </>
  );
}
