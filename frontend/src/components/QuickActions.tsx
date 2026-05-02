import { useStore } from '../store';
import { motion } from 'framer-motion';

const actions = [
  { label: 'Check Eligibility',  emoji: '✅', query: 'Am I eligible to vote in India? What are the requirements?', color: 'from-orange-50 to-amber-50 border-orange-200 hover:border-orange-300', description: 'Find out if you can vote' },
  { label: 'Register to Vote',   emoji: '📝', query: 'How do I register as a voter? Explain the steps.',          color: 'from-blue-50 to-indigo-50 border-blue-200 hover:border-blue-300', description: 'Steps to register online' },
  { label: 'Voting Process',     emoji: '🗳️', query: 'How do I cast my vote at the polling booth?',               color: 'from-green-50 to-emerald-50 border-green-200 hover:border-green-300', description: 'Learn how to use EVM' },
  { label: 'Documents Required', emoji: '🪪', query: 'What documents do I need to carry on voting day?',          color: 'from-purple-50 to-fuchsia-50 border-purple-200 hover:border-purple-300', description: 'ID proofs accepted' },
];

export const QuickActions = () => {
  const { addMessage, language } = useStore();

  const handleAction = async (query: string) => {
    addMessage({ id: `q-${Date.now()}`, sender: 'user', text: query });
    window.dispatchEvent(new CustomEvent('chunaav:send', { detail: { text: query, language } }));
  };

  return (
    <section aria-labelledby="quick-actions-heading">
      <h3 id="quick-actions-heading" className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-3">
        Quick Actions
      </h3>
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        {actions.map((action, i) => (
          <motion.button
            key={action.label}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: i * 0.05 }}
            whileHover={{ scale: 1.02, y: -1 }}
            whileTap={{ scale: 0.98 }}
            onClick={() => handleAction(action.query)}
            className={`bg-gradient-to-br ${action.color} border rounded-xl p-4 text-left transition-all cursor-pointer shadow-sm`}
            aria-label={`${action.label}: ${action.description}`}
            title={action.description}
          >
            <span className="text-2xl block mb-2" aria-hidden="true">{action.emoji}</span>
            <span className="text-sm font-semibold text-slate-700">{action.label}</span>
          </motion.button>
        ))}
      </div>
    </section>
  );
};
