import '/src/styles/Homepage.css'
import Header from '/src/components/Header.jsx'
import Footer from '/src/components/Footer.jsx'
import { Link } from 'react-router-dom'
import axios from 'axios'
import { useState } from 'react'

export default function Homepage() {
  const [message, setMessage] = useState('')
  const [selectedModel, setSelectedModel] = useState('neural')

  const handleTrainClick = async () => {
    setMessage('Training model...')
    const start = performance.now()
    try {
      await axios.post('http://localhost:5000/train', { modelType: selectedModel })
      const duration = ((performance.now() - start) / 1000).toFixed(2)
      localStorage.setItem('trainedModel', selectedModel)
      setMessage(`Model trained in ${duration}s`)
    } catch (err) {
      setMessage('Training failed: ' + err.message)
    }
  }

  return (
    <>
      <Header />
      <div className="homepageBody">
        <div className="homepageCard">
          <h1>🏠 Price Prediction App</h1>
          <p>This AI-powered app predicts housing prices based on square footage, bedrooms, and bathrooms.</p>

          <label htmlFor="modelSelector">Select Model:</label>
          <select
            id="modelSelector"
            value={selectedModel}
            onChange={(e) => setSelectedModel(e.target.value)}
          >
            <option value="neural">Neural Network</option>
            <option value="random_forest">Random Forest</option>
          </select>

          <Link to="/predict">
            <button className="homepageBtn">Start Predicting</button>
          </Link>
          <p>You must train a model to use it</p>
          <button className="homepageBtn" style={{ marginTop: '1rem' }} onClick={handleTrainClick}>
            Train Model
          </button>
          
          {message && <p style={{ marginTop: '1rem', color: '#333' }}>{message}</p>}
        </div>
      </div>
      <Footer />
    </>
  )
}
