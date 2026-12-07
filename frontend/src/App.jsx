
import { useState } from 'react'
import './App.css'

// Deployed FastAPI backend URL
const API_BASE_URL = 'https://careerpilot-ai-backend-ym0u.onrender.com'

function App() {

  // Student information
  const [student, setStudent] = useState({
    gender: 'M',
    ssc_p: '',
    ssc_b: 'Central',
    hsc_p: '',
    hsc_b: 'Central',
    hsc_s: 'Science',
    degree_p: '',
    degree_t: 'Sci&Tech',
    workex: 'No',
    etest_p: '',
    specialisation: 'Mkt&HR',
    mba_p: ''
  })

  // Resume Analyzer states
  const [resume, setResume] = useState(null)
  const [resumeAnalysis, setResumeAnalysis] = useState('')
  const [resumeLoading, setResumeLoading] = useState(false)

  // Chatbot states
  const [question, setQuestion] = useState('')
  const [answer, setAnswer] = useState('')
  const [loading, setLoading] = useState(false)

  // Student form change
  function handleChange(e) {
    const { name, value } = e.target

    setStudent({
      ...student,
      [name]: value
    })
  }

  // Placement prediction
  async function handleSubmit(e) {
    e.preventDefault()

    try {
      const response = await fetch(`${API_BASE_URL}/predict`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          ...student,
          ssc_p: Number(student.ssc_p),
          hsc_p: Number(student.hsc_p),
          degree_p: Number(student.degree_p),
          etest_p: Number(student.etest_p),
          mba_p: Number(student.mba_p)
        })
      })

      const result = await response.json()

      if (!response.ok) {
        throw new Error(result.detail || 'Prediction failed')
      }

      alert('Placement Prediction: ' + result.placement_prediction)

    } catch (error) {
      alert('Error: ' + error.message)
    }
  }

  // AI Career Chatbot
  async function handleAsk(e) {
    e.preventDefault()

    if (!question.trim()) return

    setLoading(true)
    setAnswer('')

    try {
      const response = await fetch(
        `${API_BASE_URL}/ask?question=${encodeURIComponent(question)}`,
        {
          method: 'POST'
        }
      )

      const result = await response.json()

      if (!response.ok) {
        throw new Error(result.detail || 'AI response failed')
      }

      setAnswer(result.answer)

    } catch (error) {
      setAnswer('Error: ' + error.message)
    } finally {
      setLoading(false)
    }
  }

  // AI Resume Analyzer
  async function handleResumeUpload(e) {
    e.preventDefault()

    if (!resume) {
      alert('Please select a PDF resume')
      return
    }

    const formData = new FormData()
    formData.append('file', resume)

    try {
      setResumeLoading(true)
      setResumeAnalysis('')

      const response = await fetch(
        `${API_BASE_URL}/analyze-resume`,
        {
          method: 'POST',
          body: formData
        }
      )

      const result = await response.json()

      if (!response.ok) {
        throw new Error(result.detail || 'Analysis failed')
      }

      setResumeAnalysis(result.analysis)

    } catch (error) {
      alert('Error: ' + error.message)
    } finally {
      setResumeLoading(false)
    }
  }

  return (
    <div className="app">

      <nav className="navbar">
        <h2>CareerPilot AI</h2>
        <span>Student Placement Predictor</span>
      </nav>

      <main className="hero">

        <h1>Build Your Career With AI</h1>

        <p>
          Predict your placement chances using your academic performance and skills.
        </p>

        {/* Placement Prediction Form */}

        <form className="form-card" onSubmit={handleSubmit}>

          <h2>Student Information</h2>
          <p>Enter your academic details below.</p>

          <div className="form-grid">

            <label>
              Gender
              <select name="gender" value={student.gender} onChange={handleChange}>
                <option value="M">Male</option>
                <option value="F">Female</option>
              </select>
            </label>

            <label>
              SSC Percentage
              <input type="number" name="ssc_p" value={student.ssc_p} onChange={handleChange} min="0" max="100" step="any" required />
            </label>

            <label>
              SSC Board
              <select name="ssc_b" value={student.ssc_b} onChange={handleChange}>
                <option value="Central">Central</option>
                <option value="Others">Others</option>
              </select>
            </label>

            <label>
              HSC Percentage
              <input type="number" name="hsc_p" value={student.hsc_p} onChange={handleChange} min="0" max="100" step="any" required />
            </label>

            <label>
              HSC Board
              <select name="hsc_b" value={student.hsc_b} onChange={handleChange}>
                <option value="Central">Central</option>
                <option value="Others">Others</option>
              </select>
            </label>

            <label>
              HSC Stream
              <select name="hsc_s" value={student.hsc_s} onChange={handleChange}>
                <option value="Science">Science</option>
                <option value="Commerce">Commerce</option>
                <option value="Arts">Arts</option>
              </select>
            </label>

            <label>
              Degree Percentage
              <input type="number" name="degree_p" value={student.degree_p} onChange={handleChange} min="0" max="100" step="any" required />
            </label>

            <label>
              Degree Type
              <select name="degree_t" value={student.degree_t} onChange={handleChange}>
                <option value="Sci&Tech">Science & Technology</option>
                <option value="Comm&Mgmt">Commerce & Management</option>
                <option value="Others">Others</option>
              </select>
            </label>

            <label>
              Work Experience
              <select name="workex" value={student.workex} onChange={handleChange}>
                <option value="No">No</option>
                <option value="Yes">Yes</option>
              </select>
            </label>

            <label>
              Employability Test Percentage
              <input type="number" name="etest_p" value={student.etest_p} onChange={handleChange} min="0" max="100" step="any" required />
            </label>

            <label>
              MBA Specialisation
              <select name="specialisation" value={student.specialisation} onChange={handleChange}>
                <option value="Mkt&HR">Marketing & HR</option>
                <option value="Mkt&Fin">Marketing & Finance</option>
              </select>
            </label>

            <label>
              MBA Percentage
              <input type="number" name="mba_p" value={student.mba_p} onChange={handleChange} min="0" max="100" step="any" required />
            </label>

          </div>

          <button type="submit">Predict Placement</button>

        </form>

        {/* AI Career Chatbot */}

        <div className="form-card chatbot">

          <h2>CareerPilot AI Assistant</h2>

          <p>
            Ask questions about AI/ML careers, skills, projects and interviews.
          </p>

          <form onSubmit={handleAsk}>

            <input
              type="text"
              placeholder="Ask your career question..."
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              required
            />

            <button type="submit" disabled={loading}>
              {loading ? 'Thinking...' : 'Ask AI'}
            </button>

          </form>

          {answer && (
            <div className="answer-box">
              <h3>AI Answer</h3>
              <p>{answer}</p>
            </div>
          )}

        </div>

        {/* AI Resume Analyzer */}

        <div className="form-card resume-analyzer">

          <h2>AI Resume Analyzer</h2>

          <p>
            Upload your PDF resume and get AI-powered career feedback.
          </p>

          <form onSubmit={handleResumeUpload}>

            <input
              type="file"
              accept=".pdf,application/pdf"
              onChange={(e) => {
                setResume(e.target.files[0] || null)
                setResumeAnalysis('')
              }}
              required
            />

            <button type="submit" disabled={resumeLoading}>
              {resumeLoading ? 'Analyzing...' : 'Analyze Resume'}
            </button>

          </form>

          {resumeAnalysis && (
            <div className="answer-box">
              <h3>Resume Analysis</h3>
              <p style={{ whiteSpace: 'pre-wrap' }}>
                {resumeAnalysis}
              </p>
            </div>
          )}

        </div>

      </main>

    </div>
  )
}

export default App
