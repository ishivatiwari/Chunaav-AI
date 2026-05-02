import { create } from 'zustand';

export interface Message {
  id: string;
  sender: 'user' | 'bot';
  text: string;
  suggestedActions?: string[];
}

export interface User {
  name: string;
  email: string;
  picture: string;
}

interface AppState {
  currentStep: number;
  language: string;
  messages: Message[];
  user: User | null;
  isAuthenticated: boolean;
  setLanguage: (lang: string) => void;
  setStep: (step: number) => void;
  addMessage: (msg: Message) => void;
  clearMessages: () => void;
  isChatOpen: boolean;
  toggleChat: () => void;
  login: (user: User) => void;
  logout: () => void;
}

const initialMessages: Message[] = [
  {
    id: 'welcome-1',
    sender: 'bot',
    text: "Namaste! 🙏 I'm Chunaav AI, your personal election guide.\n\nAre you a first-time voter, or have you voted before?",
    suggestedActions: ["I'm a first-time voter", "I've voted before", "I missed registration"],
  },
];

export const useStore = create<AppState>((set) => ({
  currentStep: 0,
  language: 'en',
  messages: [...initialMessages],
  isChatOpen: false,
  user: null,
  isAuthenticated: false,

  setLanguage: (lang) => set({ language: lang }),
  setStep: (step) => set({ currentStep: step }),
  addMessage: (msg) => set((state) => ({ messages: [...state.messages, msg] })),
  clearMessages: () => set({ messages: [...initialMessages] }),
  toggleChat: () => set((state) => ({ isChatOpen: !state.isChatOpen })),
  
  login: (user) => set({ user, isAuthenticated: true }),
  logout: () => set({ user: null, isAuthenticated: false }),
}));
