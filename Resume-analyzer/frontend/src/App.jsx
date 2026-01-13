// In frontend/src/App.jsx
import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [analysisResult, setAnalysisResult] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const [jobDescription, setJobDescription] = useState("");

  const handleFileChange = (event) => {
    setSelectedFile(event.target.files[0]);
    setAnalysisResult(null); // Reset results on new file select
    setError(null); // Reset error
  };

  const handleUpload = async () => {
    if (!selectedFile) {
      setError("Please select a file first.");
      return;
    }

    setIsLoading(true);
    setError(null);
    setAnalysisResult(null);

    const formData = new FormData();
    formData.append('file', selectedFile);
    formData.append('job_description', jobDescription);
    
    try {
      const response = await axios.post('http://127.0.0.1:8000/analyze/', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });
      setAnalysisResult(response.data);
    } catch (err) {
      console.error("Error uploading file:", err);
      setError("An error occurred during analysis. Please try again.");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="container">
      <h1>AI Resume Analyzer</h1>

      <div className="uploader">
        <input type="file" accept=".pdf" onChange={handleFileChange} />
        {selectedFile && <p>Selected: {selectedFile.name}</p>}
      </div>

      <div className="jd-input">
        <textarea
          placeholder="Paste job description here (optional)"
          value={jobDescription}
          onChange={(e) => setJobDescription(e.target.value)}
          rows={6}
        />
      </div>


      <button onClick={handleUpload} disabled={isLoading}>
        {isLoading ? 'Analyzing...' : 'Analyze My Resume'}
      </button>

      {error && <div className="error">{error}</div>}

      {analysisResult && (
        <div className="results-container">
          <h2>Analysis Results</h2>

          <div className="profile-header">
            <strong>Name:</strong> {analysisResult.name || 'Not Found'}
            <strong>Email:</strong> {analysisResult.email || 'Not Found'}
            <strong>Phone:</strong> {analysisResult.phone || 'Not Found'}
          </div>

          <h3>Scores</h3>
          <ul>
            <li>
              <strong>Skill Coverage:</strong>{" "}
              {analysisResult.scores.keyword.score}%
              <span style={{ color: "#666" }}>
                {" "}
                (
                {analysisResult.scores.keyword.mode === "jd"
                  ? "based on job description"
                  : `based on ${analysisResult.scores.keyword.domain} domain (inferred)`}
                )
              </span>
            </li>


            <li>
              <strong>Impact Score:</strong> {analysisResult.scores.impact.score}%
              <span style={{ color: "#666" }}>
                {" "}({analysisResult.scores.impact.action_verbs} action verbs)
              </span>
            </li>

            <li>
              <strong>Readability Score:</strong> {analysisResult.scores.readability.score}
              <span style={{ color: "#666" }}>
                {" "} (Grade level: {analysisResult.scores.readability.grade_level})
              </span>
            </li>
          </ul>

          {analysisResult.jd_match && (
            <>
              <h4>Matched Skills</h4>
              <ul className="skills-list">
                {analysisResult.jd_match.matched_skills.map((skill, idx) => (
                  <li key={idx} className="skill-tag">{skill}</li>
                ))}
              </ul>

              <h4>Missing Skills</h4>
              <ul className="skills-list">
                {analysisResult.jd_match.missing_skills.map((skill, idx) => (
                  <li key={idx} className="skill-tag missing">{skill}</li>
                ))}
              </ul>
            </>
          )}



          <h3>Found Skills</h3>
          <ul className="skills-list">
            {analysisResult.skills.length > 0 ? (
              analysisResult.skills.map((skill, index) => (
                <li key={index} className="skill-tag">{skill}</li>
              ))
            ) : (
              <p>No skills from our database were found.</p>
            )}
          </ul>
        </div>
      )}
    </div>
  );
}

export default App;