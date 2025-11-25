import React, { useState, useRef } from 'react';
import api from '../api';
import './UploadZone.css'; // We'll define specific styles here or use global

const UploadZone = ({ onAnalysisComplete }) => {
    const [isDragging, setIsDragging] = useState(false);
    const [isLoading, setIsLoading] = useState(false);
    const fileInputRef = useRef(null);

    const handleDragOver = (e) => {
        e.preventDefault();
        setIsDragging(true);
    };

    const handleDragLeave = () => {
        setIsDragging(false);
    };

    const handleDrop = (e) => {
        e.preventDefault();
        setIsDragging(false);
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            uploadFile(files[0]);
        }
    };

    const handleFileSelect = (e) => {
        if (e.target.files.length > 0) {
            uploadFile(e.target.files[0]);
        }
    };

    const uploadFile = async (file) => {
        setIsLoading(true);
        const formData = new FormData();
        formData.append('file', file);

        try {
            const response = await api.post('/upload', formData, {
                headers: { 'Content-Type': 'multipart/form-data' },
            });
            onAnalysisComplete(response.data);
        } catch (error) {
            console.error("Upload failed details:", error);
            alert(`Upload failed: ${error.response?.data?.error || error.message}. Ensure backend is running.`);
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div
            className={`glass-panel upload-zone ${isDragging ? 'dragging' : ''}`}
            onDragOver={handleDragOver}
            onDragLeave={handleDragLeave}
            onDrop={handleDrop}
            onClick={() => fileInputRef.current.click()}
        >
            <input
                type="file"
                ref={fileInputRef}
                style={{ display: 'none' }}
                accept=".pdf,.docx"
                onChange={handleFileSelect}
            />

            {isLoading ? (
                <div className="loader">
                    <div className="spinner"></div>
                    <p>Analyzing Contract...</p>
                </div>
            ) : (
                <div className="upload-content">
                    <div className="icon">📄</div>
                    <h3>Upload Contract</h3>
                    <p>Drag & drop PDF or DOCX here, or click to browse</p>
                </div>
            )}
        </div>
    );
};

export default UploadZone;
