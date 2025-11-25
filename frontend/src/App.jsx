import React, { useState } from 'react';
import UploadZone from './components/UploadZone';
import Dashboard from './components/Dashboard';

function App() {
    const [analysisData, setAnalysisData] = useState(null);

    return (
        <div className="container">
            <header style={{ textAlign: 'center', marginBottom: '3rem' }}>
                <h1 style={{
                    fontSize: '3rem',
                    background: 'linear-gradient(to right, #fff, #6366f1)',
                    WebkitBackgroundClip: 'text',
                    WebkitTextFillColor: 'transparent',
                    margin: 0
                }}>
                    LexiScan
                </h1>
                <p style={{ color: 'var(--text-muted)' }}>AI-Powered Legal Contract Analysis</p>
            </header>

            <main>
                {!analysisData ? (
                    <div className="animate-fade-in">
                        <UploadZone onAnalysisComplete={setAnalysisData} />

                        {/* Feature Grid for Landing Page */}
                        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '1rem', marginTop: '3rem' }}>
                            <div className="glass-panel" style={{ padding: '1.5rem', textAlign: 'center' }}>
                                <h3>🔍 Clause Detection</h3>
                                <p style={{ color: 'var(--text-muted)' }}>Instantly identify key clauses like Confidentiality and Indemnity.</p>
                            </div>
                            <div className="glass-panel" style={{ padding: '1.5rem', textAlign: 'center' }}>
                                <h3>⚠️ Risk Analysis</h3>
                                <p style={{ color: 'var(--text-muted)' }}>Get a risk score and explanation for potential legal pitfalls.</p>
                            </div>
                            <div className="glass-panel" style={{ padding: '1.5rem', textAlign: 'center' }}>
                                <h3>📝 Smart Rewrites</h3>
                                <p style={{ color: 'var(--text-muted)' }}>Receive AI-generated suggestions for safer wording.</p>
                            </div>
                        </div>
                    </div>
                ) : (
                    <Dashboard data={analysisData} onReset={() => setAnalysisData(null)} />
                )}
            </main>
        </div>
    );
}

export default App;
