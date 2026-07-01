import React, { useRef, useState, useEffect } from "react";
import Webcam from "react-webcam";
import axios from "axios";
import "./App.css";

function App() {
  const webcamRef = useRef(null);
  const [isLoaded, setIsLoaded] = useState(false);
  const [currentEmotion, setCurrentEmotion] = useState("neutral");
  const [advice, setAdvice] = useState("");
  const [isCoolingDown, setIsCoolingDown] = useState(false);
  const [history, setHistory] = useState([]);

  // Load history from API
  const loadHistory = async () => {
    try {
      const response = await axios.get("http://127.0.0.1:8000/api/history");
      setHistory(response.data);
    } catch (error) {
      console.error("Error loading interaction logs:", error);
    }
  };

  // 1. Load the Vision AI Models on startup
  useEffect(() => {
    const loadModels = async () => {
      // Force GPU hardware acceleration for faster tensor math
      await faceapi.tf.setBackend('webgl');
      await faceapi.tf.ready();

      const MODEL_URL = "/models";
      await faceapi.nets.tinyFaceDetector.loadFromUri(MODEL_URL);
      await faceapi.nets.faceExpressionNet.loadFromUri(MODEL_URL);
      setIsLoaded(true);
      loadHistory();
    };
    loadModels();
  }, []);

  // 2. Emotion Detection Loop (Runs every 200ms for a real-time feel)
  useEffect(() => {
    let interval;
    if (isLoaded) {
      interval = setInterval(async () => {
        if (webcamRef.current && webcamRef.current.video.readyState === 4) {
          const video = webcamRef.current.video;
          
          // inputSize: 160 makes the detection exponentially faster 
          // scoreThreshold: 0.3 allows it to lock onto faces much easier
          const options = new faceapi.TinyFaceDetectorOptions({ 
            inputSize: 160, 
            scoreThreshold: 0.3 
          });

          const detection = await faceapi
            .detectSingleFace(video, options)
            .withFaceExpressions();

          if (detection) {
            const expressions = detection.expressions;
            const dominantEmotion = Object.keys(expressions).reduce((a, b) =>
              expressions[a] > expressions[b] ? a : b
            );
            
            setCurrentEmotion(dominantEmotion);

            if (['sad', 'angry', 'fear'].includes(dominantEmotion) && !isCoolingDown) {
              fetchAdvice(dominantEmotion);
            }
          }
        }
      }, 200); // <-- Dropped from 1000ms to 200ms
    }
    return () => clearInterval(interval);
  }, [isLoaded, isCoolingDown]);

  const fetchAdvice = async (emotion) => {
    setIsCoolingDown(true);
    setAdvice("🧠 Applying CBT strategies...");

    try {
      const response = await axios.post("http://127.0.0.1:8000/api/get-advice", {
        emotion: emotion
      });

      const newAdvice = response.data.advice;
      setAdvice(newAdvice);

      const speech = new SpeechSynthesisUtterance(newAdvice);
      speech.rate = 0.85;
      window.speechSynthesis.speak(speech);

      // Refresh analytics table cleanly without resetting app state
      loadHistory();

    } catch (error) {
      console.error("API Error:", error);
      setAdvice("Connection failed. Check if server backend is up.");
    }

    setTimeout(() => {
      setIsCoolingDown(false);
      setAdvice("");
    }, 15000);
  };

  return (
    <div className="dashboard-container">
      <aside className="sidebar">
        <div className="logo-area">
          <h2>Vaidya Companion 🧠</h2>
          <span className="badge-v2">v2.5 Full-Stack</span>
        </div>
        <nav className="nav-info">
          <div className="status-item">
            <span className="status-dot green"></span>
            Vision Core: Active
          </div>
          <div className="status-item">
            <span className="status-dot green"></span>
            Ollama Model: Local Phi3
          </div>
        </nav>
      </aside>

      <main className="main-viewport">
        <header className="top-banner">
          <div>
            <h1>Therapeutic Workspace</h1>
            <p>Real-time cognitive behavioral tracking panel.</p>
          </div>
        </header>

        <div className="grid-layout">
          {/* Live Engine Stream Component */}
          <section className="card tracking-card">
            <h3>Live Vision Input</h3>
            <div className="video-box">
              {!isLoaded ? (
                <div className="shimmer-loader">Loading AI Models...</div>
              ) : (
                <Webcam ref={webcamRef} muted={true} className="native-video" />
              )}
              <div className="emotion-overlay">
                Current State: <strong className="highlight-text">{currentEmotion.toUpperCase()}</strong>
              </div>
            </div>

            <div className="response-box">
              <h4>Active Clinical Guidance:</h4>
              <div className={`dynamic-bubble ${advice ? 'active' : ''}`}>
                {advice || "System scanning... Maintain face visibility to run evaluation."}
              </div>
              {isCoolingDown && (
                <div className="progressbar-container">
                  <div className="progressbar-fill"></div>
                  <span className="progress-label">Refractory Cooldown Period (15s)</span>
                </div>
              )}
            </div>
          </section>

          {/* Session History Log Component */}
          <section className="card logs-card">
            <h3>Historical Analytics Log</h3>
            <div className="table-wrapper">
              {history.length === 0 ? (
                <p className="empty-notice">No entries recorded in SQLite memory.</p>
              ) : (
                <table className="analytics-table">
                  <thead>
                    <tr>
                      <th>Timestamp</th>
                      <th>Trigger Condition</th>
                      <th>CBT Strategy Prescribed</th>
                    </tr>
                  </thead>
                  <tbody>
                    {history.map((item, index) => (
                      <tr key={index} className="log-row animate-fade-in">
                        <td className="time-col">{item.timestamp}</td>
                        <td>
                          <span className={`tag-emotion ${item.emotion}`}>
                            {item.emotion}
                          </span>
                        </td>
                        <td className="text-col">{item.ai_response}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </div>
          </section>
        </div>
      </main>
    </div>
  );
}

export default App;