import React from 'react';
import api from '../api';
import './Dashboard.css';

const Dashboard = ({ data, onReset }) => {
    const { risk_assessment, clauses, summary, rewrite_suggestions, report_url } = data;

    const getRiskColor = (level) => {
        switch (level?.toLowerCase()) {
            case 'high': return 'var(--danger)';
            case 'medium': return 'var(--warning)';
            case 'low': return 'var(--success)';
            default: return 'var(--text-muted)';
        }
    };

    const handleDownload = () => {
        window.open(`http://localhost:5001${report_url}`, '_blank');
    };

    return (
        <div className="dashboard animate-fade-in">
            <div className="dashboard-header">
                <button onClick={onReset} className="btn-back">← Upload New</button>
                <h2>Analysis Report</h2>
                <button onClick={handleDownload} className="btn-primary">Download PDF</button>
            </div>

            <div className="grid-container">
                {/* Risk Score Card */}
                <div className="glass-panel card risk-card">
                    <h3>Risk Score</h3>
                    <div className="score-circle" style={{ borderColor: getRiskColor(risk_assessment.level) }}>
                        <span className="score-number">{risk_assessment.score}</span>
                        <span className="score-label">{risk_assessment.level} Risk</span>
                    </div>
                    <p className="risk-explanation">{risk_assessment.explanation}</p>
                </div>

                {/* Summary Card */}
                <div className="glass-panel card summary-card">
                    <h3>Executive Summary</h3>
                    <p>{summary}</p>
                </div>

                {/* Clauses List */}
                <div className="glass-panel card clauses-card">
                    <h3>Detected Clauses</h3>
                    <div className="scroll-area">
                        {clauses.map((clause, index) => (
                            <div key={index} className="clause-item">
                                <span className="clause-tag">{clause.clause_type}</span>
                                <p>{clause.text}</p>
                            </div>
                        ))}
                    </div>
                </div>

                {/* Rewrite Suggestions */}
                <div className="glass-panel card rewrites-card">
                    <h3>Rewrite Suggestions</h3>
                    <div className="scroll-area">
                        {Object.entries(rewrite_suggestions).map(([original, suggestion], index) => (
                            <div key={index} className="rewrite-item">
                                <div className="original">
                                    <strong>Original:</strong>
                                    <p>{original}</p>
                                </div>
                                <div className="suggestion">
                                    <strong>Suggestion:</strong>
                                    <p>{suggestion}</p>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
