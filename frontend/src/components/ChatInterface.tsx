import { useState, useRef, useEffect, useCallback } from 'react';
import { useStore } from '../store';
import { Send, Bot, Loader2, RotateCcw } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

const BACKEND = '/api'; // uses Vite proxy in dev, same-origin in production

export const ChatInterface = () => {
  const { messages, addMessage, language, setStep, clearMessages } = useStore();
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const isLoadingRef = useRef(false);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => { scrollToBottom(); }, [messages]);

  const handleSend = useCallback(async (text: string, skipUserBubble = false) => {
    if (!text.trim() || isLoadingRef.current) return;

    if (!skipUserBubble) {
      addMessage({ id: `u-${Date.now()}`, sender: 'user' as const, text });
    }
    setInput('');
    setIsLoading(true);
    isLoadingRef.current = true;

    try {
      const res = await fetch(`${BACKEND}/chat/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: text, language, session_id: 'user_session' }),
      });

      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();

      const botMsg = {
        id: `b-${Date.now()}`,
        sender: 'bot' as const,
        text: data.response,
        suggestedActions: data.suggested_actions ?? [],
      };

      const intentStepMap: Record<string, number> = {
        eligibility: 0,
        registration: 1,
        documents: 2,
        voting_process: 3,
      };
      if (data.intent in intentStepMap) {
        setStep(intentStepMap[data.intent]);
      }

      addMessage(botMsg);
    } catch (err) {
      addMessage({
        id: `e-${Date.now()}`,
        sender: 'bot',
        text: "Sorry, I couldn't connect to the AI. Please make sure the backend is running and try again.",
        suggestedActions: ['Check Eligibility', 'How to Register', 'Documents Required'],
      });
    } finally {
      setIsLoading(false);
      isLoadingRef.current = false;
    }
  }, [addMessage, language, setStep]);

  // Listen to global quick-action events from QuickActions component
  useEffect(() => {
    const handler = (e: Event) => {
      const ce = e as CustomEvent<{ text: string }>;
      handleSend(ce.detail.text, true); // user bubble already added by QuickActions
    };
    window.addEventListener('chunaav:send', handler);
    return () => window.removeEventListener('chunaav:send', handler);
  }, [handleSend]);

  return (
    <div className="flex flex-col h-[580px] md:h-[640px] w-full bg-white rounded-2xl shadow-lg overflow-hidden border border-slate-200/60">
      {/* Header */}
      <div
        className="px-5 py-4 text-white flex items-center justify-between"
        style={{ background: 'linear-gradient(135deg, #f97316 0%, #ea580c 100%)' }}
      >
        <div className="flex items-center gap-3">
          <div className="w-9 h-9 bg-white/20 rounded-xl flex items-center justify-center backdrop-blur-sm">
            <Bot className="w-5 h-5 text-white" />
          </div>
          <div>
            <h2 className="font-bold text-base leading-tight">Chunaav AI Assistant</h2>
            <p className="text-orange-100 text-xs mt-0.5 flex items-center gap-1">
              <span className="w-2 h-2 bg-india-green-400 rounded-full inline-block animate-pulse" />
              Online · Powered by Gemini
            </p>
          </div>
        </div>
        <button
          onClick={clearMessages}
          title="Reset conversation"
          className="w-8 h-8 bg-white/20 hover:bg-white/30 rounded-lg flex items-center justify-center transition-colors"
        >
          <RotateCcw className="w-4 h-4 text-white" />
        </button>
      </div>

      {/* Messages */}
      <div 
        className="flex-1 overflow-y-auto p-4 space-y-3 bg-slate-50"
        role="log"
        aria-live="polite"
        aria-relevant="additions"
        aria-label="Chat messages"
      >
        <AnimatePresence initial={false}>
          {messages.map((msg) => (
            <motion.div
              key={msg.id}
              initial={{ opacity: 0, y: 8 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.25 }}
              className={`flex ${msg.sender === 'user' ? 'justify-end' : 'justify-start'} gap-2`}
            >
              {msg.sender === 'bot' && (
                <div 
                  className="w-7 h-7 rounded-lg flex-shrink-0 flex items-center justify-center mt-0.5" 
                  style={{ background: 'linear-gradient(135deg, #f97316, #ea580c)' }}
                  aria-hidden="true"
                >
                  <Bot className="w-4 h-4 text-white" />
                </div>
              )}

              <div className={`max-w-[82%] ${msg.sender === 'user' ? 'items-end' : 'items-start'} flex flex-col gap-2`}>
                <div
                  className={`rounded-2xl px-4 py-3 text-sm leading-relaxed shadow-sm ${
                    msg.sender === 'user'
                      ? 'text-white rounded-br-sm'
                      : 'bg-white text-slate-800 border border-slate-100 rounded-bl-sm'
                  }`}
                  style={msg.sender === 'user' ? { background: 'linear-gradient(135deg, #22c55e, #16a34a)' } : {}}
                  aria-label={`${msg.sender === 'user' ? 'You' : 'Assistant'} said: ${msg.text}`}
                >
                  {msg.text.split('\n').map((line, i) => (
                    <p key={i} className={i > 0 ? 'mt-1' : ''}>{line}</p>
                  ))}
                </div>

                {/* Suggested Actions */}
                {msg.suggestedActions && msg.suggestedActions.length > 0 && (
                  <div className="flex flex-wrap gap-2" role="group" aria-label="Suggested follow-up actions">
                    {msg.suggestedActions.map((action, i) => (
                      <motion.button
                        key={i}
                        whileHover={{ scale: 1.02 }}
                        whileTap={{ scale: 0.98 }}
                        onClick={() => handleSend(action)}
                        className="text-xs px-3 py-1.5 bg-saffron-50 hover:bg-saffron-100 text-saffron-700 rounded-full font-medium border border-saffron-200 transition-colors cursor-pointer"
                        aria-label={`Action: ${action}`}
                      >
                        {action}
                      </motion.button>
                    ))}
                  </div>
                )}
              </div>
            </motion.div>
          ))}
        </AnimatePresence>

        {isLoading && (
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="flex gap-2" aria-live="assertive">
            <div className="w-7 h-7 rounded-lg flex-shrink-0 flex items-center justify-center" style={{ background: 'linear-gradient(135deg, #f97316, #ea580c)' }} aria-hidden="true">
              <Bot className="w-4 h-4 text-white" />
            </div>
            <div className="bg-white border border-slate-100 rounded-2xl rounded-bl-sm px-4 py-3 shadow-sm flex items-center gap-2">
              <Loader2 className="w-4 h-4 animate-spin text-saffron-500" />
              <span className="text-xs text-slate-400">Chunaav AI is thinking…</span>
            </div>
          </motion.div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Input */}
      <div className="p-4 bg-white border-t border-slate-100">
        <form
          onSubmit={(e) => { e.preventDefault(); handleSend(input); }}
          className="flex gap-2 items-center"
          role="search"
        >
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder={language === 'hi' ? 'अपना प्रश्न लिखें…' : 'Ask about elections, voting, eligibility…'}
            className="flex-1 bg-slate-50 border border-slate-200 rounded-xl px-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:border-transparent transition-all"
            style={{ '--tw-ring-color': '#f97316' } as React.CSSProperties}
            aria-label="Chat input field"
          />
          <motion.button
            type="submit"
            disabled={!input.trim() || isLoading}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            className="text-white rounded-xl p-2.5 transition-all disabled:opacity-40 disabled:cursor-not-allowed flex items-center justify-center w-11 h-11 flex-shrink-0 cursor-pointer"
            style={{ background: 'linear-gradient(135deg, #f97316, #ea580c)' }}
            aria-label="Send message"
          >
            <Send className="w-4 h-4" />
          </motion.button>
        </form>
      </div>
    </div>
  );
};
