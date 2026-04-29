import { useStore } from '../store';
import { CheckCircle2 } from 'lucide-react';
import { motion } from 'framer-motion';

const steps = [
  { id: 0, title: 'Eligibility', emoji: '✅' },
  { id: 1, title: 'Register',   emoji: '📝' },
  { id: 2, title: 'Documents',  emoji: '🪪' },
  { id: 3, title: 'Vote!',      emoji: '🗳️' },
];

export const JourneyStepper = () => {
  const { currentStep } = useStore();

  return (
    <div className="w-full py-4 px-2">
      <div className="relative flex justify-between items-center">
        {/* Track */}
        <div className="absolute left-0 top-4 w-full h-1 bg-slate-100 rounded-full" />
        <motion.div
          className="absolute left-0 top-4 h-1 rounded-full"
          style={{ background: 'linear-gradient(to right, #f97316, #22c55e)' }}
          initial={{ width: '0%' }}
          animate={{ width: `${(currentStep / (steps.length - 1)) * 100}%` }}
          transition={{ duration: 0.6, ease: 'easeInOut' }}
        />

        {steps.map((step) => {
          const isCompleted = currentStep > step.id;
          const isCurrent = currentStep === step.id;

          return (
            <div key={step.id} className="relative flex flex-col items-center z-10">
              <motion.div
                animate={{
                  scale: isCurrent ? 1.15 : 1,
                  boxShadow: isCurrent ? '0 0 0 4px rgba(249,115,22,0.2)' : '0 0 0 0px transparent',
                }}
                transition={{ duration: 0.3 }}
                className={`w-8 h-8 rounded-full border-2 flex items-center justify-center text-sm transition-colors duration-300 ${
                  isCompleted
                    ? 'bg-india-green-500 border-india-green-500'
                    : isCurrent
                    ? 'bg-saffron-500 border-saffron-500'
                    : 'bg-white border-slate-200'
                }`}
              >
                {isCompleted ? (
                  <CheckCircle2 className="w-4 h-4 text-white" />
                ) : (
                  <span>{isCurrent ? step.emoji : <span className="text-slate-400 text-xs font-bold">{step.id + 1}</span>}</span>
                )}
              </motion.div>
              <span className={`mt-2 text-xs font-semibold whitespace-nowrap ${isCurrent ? 'text-saffron-600' : isCompleted ? 'text-india-green-600' : 'text-slate-400'}`}>
                {step.title}
              </span>
            </div>
          );
        })}
      </div>
    </div>
  );
};
