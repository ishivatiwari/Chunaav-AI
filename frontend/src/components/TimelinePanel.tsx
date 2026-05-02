import { useEffect, useState } from 'react';
import { Calendar, Loader2 } from 'lucide-react';
import { motion } from 'framer-motion';

interface TimelineEvent {
  id: number;
  title: string;
  date: string;
  description: string;
  status: string;
}

const statusColors: Record<string, string> = {
  upcoming: '#f97316',
  active: '#22c55e',
  completed: '#94a3b8',
};

export const TimelinePanel = () => {
  const [events, setEvents] = useState<TimelineEvent[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/timeline/')
      .then((r) => r.json())
      .then((d) => { setEvents(d.events); setLoading(false); })
      .catch(() => setLoading(false));
  }, []);

  return (
    <section 
      className="bg-white rounded-2xl shadow-sm border border-slate-200/60 p-6 sticky top-24"
      aria-labelledby="timeline-heading"
    >
      <div className="flex items-center gap-2 mb-6">
        <div className="w-8 h-8 rounded-lg flex items-center justify-center" style={{ background: 'linear-gradient(135deg, #f97316, #ea580c)' }}>
          <Calendar className="w-4 h-4 text-white" aria-hidden="true" />
        </div>
        <h3 id="timeline-heading" className="text-base font-bold text-slate-800">Election Timeline</h3>
      </div>

      {loading ? (
        <div className="flex justify-center py-8" role="status">
          <Loader2 className="w-6 h-6 animate-spin text-saffron-500" />
          <span className="sr-only">Loading timeline events...</span>
        </div>
      ) : (
        <div className="relative ml-2">
          <div className="absolute left-[7px] top-2 bottom-2 w-0.5 bg-slate-100 rounded-full" />

          <div className="space-y-6" role="list">
            {events.map((event, i) => {
              const color = statusColors[event.status] ?? '#94a3b8';
              return (
                <motion.div
                  key={event.id}
                  initial={{ opacity: 0, x: -10 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: i * 0.1 }}
                  className="relative pl-6"
                  role="listitem"
                >
                  <span
                    className="absolute left-0 top-1.5 w-3.5 h-3.5 rounded-full border-2 border-white z-10"
                    style={{ background: color, boxShadow: `0 0 0 3px ${color}22` }}
                    aria-hidden="true"
                  />
                  <div className="text-[11px] font-bold uppercase tracking-wider mb-1" style={{ color }}>
                    {event.status === 'active' ? '🟢 Active' : event.status === 'completed' ? '✅ Done' : '📅 Upcoming'}
                    <span className="sr-only">{event.status}</span>
                  </div>
                  <h4 className="text-sm font-semibold text-slate-900 leading-tight">{event.title}</h4>
                  <p className="text-xs text-slate-500 mt-0.5 font-medium">
                    <time dateTime={event.date}>
                      {new Date(event.date).toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' })}
                    </time>
                  </p>
                  <p className="text-xs text-slate-500 mt-1 leading-relaxed">{event.description}</p>
                </motion.div>
              );
            })}
          </div>
        </div>
      )}

      <div className="mt-6 p-3 rounded-xl text-xs text-amber-800 font-medium" style={{ background: 'linear-gradient(to right, #fff7ed, #fef3c7)', border: '1px solid #fde68a' }}>
        💡 Ask the AI assistant about any upcoming election dates!
      </div>
    </section>
  );
};
