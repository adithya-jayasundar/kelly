import React, { useState, useRef, useEffect } from 'react';
import { Send, BookOpen, Loader2, Zap, AlertCircle } from 'lucide-react';
import axios from 'axios';

const ChatInterface = () => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [systemStatus, setSystemStatus] = useState(null);
  const messagesEndRef = useRef(null);
  
  // Use /api for production (same domain), localhost for development
  const API_URL = import.meta.env.VITE_API_URL || 
                  (import.meta.env.PROD ? '/api' : 'http://localhost:5000/api');

  useEffect(() => {
    checkHealth();
    loadGreeting();
  }, []);

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const checkHealth = async () => {
    try {
      const response = await axios.get(`${API_URL}/health`);
      setSystemStatus(response.data);
    } catch (error) {
      setSystemStatus({ status: 'unhealthy', error: 'Cannot connect to backend' });
    }
  };

  const loadGreeting = async () => {
    try {
      const response = await axios.get(`${API_URL}/greeting`);
      setMessages([{ role: 'assistant', content: response.data.greeting }]);
    } catch (error) {
      setMessages([{
        role: 'assistant',
        content: `Greetings, seeker of truth and light,
I'm Kelly, who questions with poetic sight.
Ask me of AI, its claims and its fame,
And I'll verse my doubts in analytical frame.`
      }]);
    }
  };

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userMessage = input.trim();
    setInput('');
    setMessages(prev => [...prev, { role: 'user', content: userMessage }]);
    setIsLoading(true);

    try {
      const response = await axios.post(`${API_URL}/chat`, {
        message: userMessage
      });

      setMessages(prev => [...prev, {
        role: 'assistant',
        content: response.data.response,
        provider: response.data.provider,
        model: response.data.model
      }]);
    } catch (error) {
      console.error('Error:', error);
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: 'An error occurred while reaching the depths of thought. Please try again, or check if the backend is running.'
      }]);
    } finally {
      setIsLoading(false);
    }
  };

  const suggestedQuestions = [
    "What do you think about AGI?",
    "Will AI replace all jobs?",
    "Are AI models sentient?",
    "Tell me about AI bias",
    "Can we trust AI systems?"
  ];

  return (
    <div className="flex flex-col h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      {/* Header */}
      <div className="bg-slate-800/50 backdrop-blur-sm border-b border-purple-500/30 p-4 shadow-lg">
        <div className="max-w-4xl mx-auto">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <BookOpen className="w-8 h-8 text-purple-400" />
              <div>
                <h1 className="text-2xl font-bold text-white">Kelly</h1>
                <p className="text-sm text-purple-300">The Skeptical AI Poet Scientist</p>
              </div>
            </div>
            
            {/* Status Indicator */}
            {systemStatus && (
              <div className="flex items-center gap-2 text-xs">
                {systemStatus.status === 'healthy' ? (
                  <>
                    <Zap className="w-4 h-4 text-green-400" />
                    <span className="text-green-400">
                      {systemStatus.provider} • {systemStatus.model?.split('/').pop()?.split(':')[0]}
                    </span>
                  </>
                ) : (
                  <>
                    <AlertCircle className="w-4 h-4 text-red-400" />
                    <span className="text-red-400">Offline</span>
                  </>
                )}
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4">
        <div className="max-w-4xl mx-auto space-y-4">
          {messages.map((msg, idx) => (
            <div
              key={idx}
              className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`max-w-[80%] rounded-lg p-4 ${
                  msg.role === 'user'
                    ? 'bg-purple-600 text-white'
                    : 'bg-slate-800/70 text-purple-100 border border-purple-500/30'
                }`}
              >
                <pre className="whitespace-pre-wrap font-serif leading-relaxed text-sm md:text-base">
                  {msg.content}
                </pre>
              </div>
            </div>
          ))}
          
          {isLoading && (
            <div className="flex justify-start">
              <div className="bg-slate-800/70 text-purple-100 border border-purple-500/30 rounded-lg p-4">
                <div className="flex items-center gap-2">
                  <Loader2 className="w-5 h-5 animate-spin" />
                  <span className="text-sm">Kelly is composing verses...</span>
                </div>
              </div>
            </div>
          )}
          
          {/* Suggested Questions */}
          {messages.length === 1 && !isLoading && (
            <div className="flex flex-col items-center gap-3 mt-8">
              <p className="text-purple-300 text-sm">Try asking Kelly:</p>
              <div className="flex flex-wrap gap-2 justify-center">
                {suggestedQuestions.map((q, idx) => (
                  <button
                    key={idx}
                    onClick={() => setInput(q)}
                    className="bg-slate-800/50 hover:bg-slate-700/50 border border-purple-500/30 text-purple-200 px-3 py-2 rounded-lg text-sm transition-colors"
                  >
                    {q}
                  </button>
                ))}
              </div>
            </div>
          )}
          
          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* Input */}
      <div className="bg-slate-800/50 backdrop-blur-sm border-t border-purple-500/30 p-4">
        <form onSubmit={handleSubmit} className="max-w-4xl mx-auto flex gap-2">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask Kelly about AI..."
            className="flex-1 bg-slate-700/50 border border-purple-500/30 rounded-lg px-4 py-3 text-white placeholder-purple-300/50 focus:outline-none focus:border-purple-400"
            disabled={isLoading}
          />
          <button
            type="submit"
            disabled={isLoading || !input.trim()}
            className="bg-purple-600 hover:bg-purple-700 disabled:bg-slate-700 disabled:cursor-not-allowed text-white rounded-lg px-6 py-3 flex items-center gap-2 transition-colors"
          >
            <Send className="w-5 h-5" />
          </button>
        </form>
      </div>
    </div>
  );
};

export default ChatInterface;
