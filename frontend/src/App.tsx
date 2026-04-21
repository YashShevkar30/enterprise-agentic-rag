import React, { useState } from 'react';
import Plot from 'react-plotly.js';

export default function App() {
  const [messages, setMessages] = useState<{role: 'user' | 'agent', content: string}[]>([
    { role: 'agent', content: 'Hello! I am your Enterprise Agentic RAG assistant. Upload your documents and ask me anything.' }
  ]);
  const [input, setInput] = useState('');
  const [uploadProgress, setUploadProgress] = useState(0);

  const handleSend = () => {
    if (!input.trim()) return;
    setMessages([...messages, { role: 'user', content: input }]);
    setInput('');
    setTimeout(() => {
        setMessages(prev => [...prev, { role: 'agent', content: 'Processing query with LangGraph pipeline...' }]);
    }, 1000);
  };

  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      setUploadProgress(10);
      const interval = setInterval(() => {
        setUploadProgress(prev => {
          if (prev >= 100) {
            clearInterval(interval);
            return 100;
          }
          return prev + 20;
        });
      }, 500);
    }
  };

  return (
    <div className="app-container">
      <aside className="sidebar">
        <div className="brand">
          <div className="logo"></div>
          <h2>Enterprise RAG</h2>
        </div>
        
        <div className="upload-section">
          <h3>Data Ingestion</h3>
          <div className="file-drop-area">
            <span className="upload-icon">📄</span>
            <p>Upload PDF documents</p>
            <input type="file" accept=".pdf" onChange={handleFileUpload} />
          </div>
          {uploadProgress > 0 && uploadProgress < 100 && (
              <div className="progress-bar">
                <div className="progress-fill" style={{ width: `${uploadProgress}%` }}></div>
              </div>
          )}
          {uploadProgress === 100 && <p className="success-text">Document embedded successfully!</p>}
        </div>

        <div className="analytics-section">
            <h3>Insights Dashboard</h3>
            <div className="chart-container">
              <Plot
                  data={[
                    {
                      x: ['Q1', 'Q2', 'Q3', 'Q4'],
                      y: [2, 6, 3, 5],
                      type: 'scatter',
                      mode: 'lines+markers',
                      marker: {color: '#8b5cf6'},
                      line: {color: '#8b5cf6', width: 3}
                    },
                  ]}
                  layout={{
                      width: 250, 
                      height: 200, 
                      margin: {t: 20, r: 10, l: 30, b: 30},
                      paper_bgcolor: 'rgba(0,0,0,0)',
                      plot_bgcolor: 'rgba(0,0,0,0)',
                      font: { color: '#a1a1aa' }
                  }}
                  config={{displayModeBar: false}}
              />
            </div>
        </div>
      </aside>

      <main className="chat-interface">
        <header className="chat-header">
          <h1>Agentic Reasoning</h1>
          <div className="status-badge">
            <span className="dot"></span> Online
          </div>
        </header>

        <div className="message-list">
          {messages.map((msg, idx) => (
            <div key={idx} className={`message ${msg.role}`}>
              <div className="avatar">
                {msg.role === 'agent' ? '🤖' : '👤'}
              </div>
              <div className="bubble">
                <p>{msg.content}</p>
              </div>
            </div>
          ))}
        </div>

        <div className="input-area">
          <input 
            type="text" 
            placeholder="Ask about your financial reports, PDFs, or structured data..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSend()}
          />
          <button onClick={handleSend}>Send</button>
        </div>
      </main>
    </div>
  );
}
