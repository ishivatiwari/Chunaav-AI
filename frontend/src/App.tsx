import { useState } from 'react';
import { JourneyStepper } from './components/JourneyStepper';
import { ChatInterface } from './components/ChatInterface';
import { QuickActions } from './components/QuickActions';
import { TimelinePanel } from './components/TimelinePanel';
import { useStore } from './store';
import { Globe, Vote, ChevronDown, Shield } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

function App() {
  const { language, setLanguage, currentStep, isAuthenticated, user, login, logout } = useStore();
  const [started, setStarted] = useState(false);

  const heroText = language === 'hi'
    ? { title: 'आपका व्यक्तिगत', highlight: 'चुनाव मार्गदर्शक', sub: 'भारत के सबसे बड़े लोकतंत्र में अपनी आवाज़ सुनिश्चित करें।', cta: 'अपनी मतदान यात्रा शुरू करें →' }
    : { title: 'Your Personal', highlight: 'Election Guide', sub: "Simple, guided steps to ensure your voice is heard in the world's largest democracy.", cta: 'Start Your Voting Journey →' };

  return (
    <div className="min-h-screen flex flex-col" style={{ background: 'linear-gradient(135deg, #fff7ed 0%, #f0fdf4 50%, #f8fafc 100%)' }}>
      {/* Navbar */}
      <nav className="bg-white/80 backdrop-blur-md shadow-sm border-b border-slate-200/60 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
          {/* Logo */}
          <div className="flex items-center gap-2.5">
            <div className="w-9 h-9 rounded-xl flex items-center justify-center shadow-md" style={{ background: 'linear-gradient(135deg, #f97316, #ea580c)' }}>
              <Vote className="w-5 h-5 text-white" />
            </div>
            <div>
              <h1 className="text-lg font-bold leading-none" style={{ background: 'linear-gradient(to right, #ea580c, #16a34a)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
                Chunaav AI
              </h1>
              <p className="text-[10px] text-slate-400 font-medium leading-none mt-0.5">Smart Election Guide</p>
            </div>
          </div>

          {/* Auth & Language */}
          <div className="flex items-center gap-4">
            <div className="flex items-center gap-2 bg-slate-100 rounded-full px-3 py-1.5">
              <Globe className="w-4 h-4 text-slate-500" aria-hidden="true" />
              <select
                value={language}
                onChange={(e) => setLanguage(e.target.value)}
                className="bg-transparent text-slate-700 text-sm font-medium outline-none cursor-pointer"
                aria-label="Select Language"
              >
                <option value="en">English</option>
                <option value="hi">हिंदी</option>
              </select>
            </div>

            <AnimatePresence mode="wait">
              {!isAuthenticated ? (
                <motion.button
                  key="login"
                  initial={{ opacity: 0, scale: 0.9 }}
                  animate={{ opacity: 1, scale: 1 }}
                  exit={{ opacity: 0, scale: 0.9 }}
                  onClick={() => login({ name: 'Demo User', email: 'demo@example.com', picture: '' })}
                  className="hidden md:flex items-center gap-2 bg-white border border-slate-200 hover:bg-slate-50 text-slate-700 text-sm font-semibold px-4 py-1.5 rounded-full shadow-sm transition-all cursor-pointer"
                  aria-label="Sign in with Google"
                >
                  <img src="https://www.gstatic.com/firebasejs/ui/2.0.0/images/auth/google.svg" className="w-4 h-4" alt="" />
                  Sign in
                </motion.button>
              ) : (
                <motion.div
                  key="user"
                  initial={{ opacity: 0, x: 10 }}
                  animate={{ opacity: 1, x: 0 }}
                  className="flex items-center gap-3"
                >
                  <div className="hidden md:block text-right">
                    <p className="text-xs font-bold text-slate-700">{user?.name}</p>
                    <button onClick={logout} className="text-[10px] text-red-500 hover:underline cursor-pointer">Logout</button>
                  </div>
                  <div className="w-8 h-8 rounded-full bg-slate-200 flex items-center justify-center text-xs font-bold text-slate-500 border border-slate-300">
                    DU
                  </div>
                </motion.div>
              )}
            </AnimatePresence>
          </div>
        </div>
      </nav>

      <main className="flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 py-8 flex flex-col gap-8" role="main">

        {/* Hero Section */}
        <AnimatePresence>
          {!started && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20, height: 0 }}
              transition={{ duration: 0.4 }}
              className="text-center py-8"
            >
              {/* Badge */}
              <motion.div
                initial={{ opacity: 0, scale: 0.8 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ delay: 0.1 }}
                className="inline-flex items-center gap-2 bg-saffron-50 border border-saffron-200 text-saffron-700 text-xs font-semibold px-4 py-1.5 rounded-full mb-6"
              >
                <Shield className="w-3.5 h-3.5" aria-hidden="true" />
                Powered by Gemini AI · Non-partisan · Educational
              </motion.div>

              <motion.h1
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.15 }}
                className="text-4xl md:text-6xl font-extrabold text-slate-900 mb-4 tracking-tight leading-tight"
              >
                {heroText.title}{' '}
                <span style={{ background: 'linear-gradient(to right, #f97316, #22c55e)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
                  {heroText.highlight}
                </span>
              </motion.h1>

              <motion.p
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.2 }}
                className="text-lg text-slate-500 max-w-2xl mx-auto mb-8"
              >
                {heroText.sub}
              </motion.p>

              {/* Stats */}
              <motion.div
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.25 }}
                className="flex justify-center gap-8 mb-10"
                aria-label="Election Statistics"
              >
                {[
                  { num: '96.8Cr+', label: 'Registered Voters' },
                  { num: '10.5L+', label: 'Polling Stations' },
                  { num: '28+', label: 'States Covered' },
                ].map((stat) => (
                  <div key={stat.label} className="text-center">
                    <p className="text-2xl font-bold text-slate-900">{stat.num}</p>
                    <p className="text-xs text-slate-500 mt-0.5">{stat.label}</p>
                  </div>
                ))}
              </motion.div>

              <motion.button
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ delay: 0.3 }}
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.97 }}
                onClick={() => setStarted(true)}
                className="inline-flex items-center gap-2 text-white font-bold text-lg px-8 py-4 rounded-2xl shadow-lg cursor-pointer transition-all"
                style={{ background: 'linear-gradient(135deg, #f97316, #ea580c)', boxShadow: '0 8px 32px rgba(249,115,22,0.35)' }}
                aria-label={heroText.cta}
              >
                {heroText.cta}
              </motion.button>
            </motion.div>
          )}
        </AnimatePresence>

        {/* Journey Progress (shown after start) */}
        {started && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-white rounded-2xl shadow-sm border border-slate-200/60 p-6"
            role="region"
            aria-label="Voting Journey Progress"
          >
            <div className="text-center mb-1">
              <h2 className="text-base font-semibold text-slate-700">Your Voting Journey</h2>
              <p className="text-xs text-slate-400 mt-0.5">Step {currentStep + 1} of 4 — {['Check Eligibility', 'Register to Vote', 'Prepare Documents', 'Cast Your Vote'][currentStep]}</p>
            </div>
            <JourneyStepper />
          </motion.div>
        )}

        {/* Quick Actions */}
        {started && (
          <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.05 }}>
            <QuickActions />
          </motion.div>
        )}

        {/* Main grid: Timeline + Chat */}
        {started && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.1 }}
            className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start"
          >
            {/* Left: Timeline */}
            <div className="lg:col-span-4 hidden lg:block">
              <TimelinePanel />
            </div>

            {/* Right: Chat */}
            <div className="lg:col-span-8">
              <ChatInterface />
            </div>
          </motion.div>
        )}

        {/* Show scroll hint when not started */}
        {!started && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.6 }}
            className="flex flex-col items-center gap-2 text-slate-400 pb-4"
          >
            <p className="text-sm">Scroll to explore features</p>
            <ChevronDown className="w-5 h-5 animate-bounce" />
          </motion.div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-slate-200/60 py-5 mt-auto">
        <div className="max-w-7xl mx-auto px-4 flex flex-col sm:flex-row items-center justify-between gap-2 text-xs text-slate-400">
          <p>© 2026 Chunaav AI · For educational purposes only.</p>
          <p>Always verify with the official <span className="text-saffron-600 font-medium">Election Commission of India</span> website.</p>
        </div>
      </footer>
    </div>
  );
}

export default App;
