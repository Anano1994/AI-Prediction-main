import Header from '/src/components/Header.jsx'
import Footer from '/src/components/Footer.jsx'
import '/src/styles/PredictPage.css'
import { useState, useEffect } from 'react'
import axios from 'axios'

export default function PredictPage() {
  const [formData, setFormData] = useState({
    feature1: '',
    feature2: '',
    feature3: '',
  })
  const [modelType, setModelType] = useState('neural')
  const [prediction, setPrediction] = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    const trained = localStorage.getItem('trainedModel') || 'neural'
    setModelType(trained)
  }, [])

  const handleChange = (e) =>
    setFormData({ ...formData, [e.target.name]: e.target.value })

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    try {
      const res = await axios.post(
        `http://localhost:5000/predict/${modelType === 'random_forest' ? 'forest' : 'neural'}`,
        {
          feature1: Number(formData.feature1),
          feature2: Number(formData.feature2),
          feature3: Number(formData.feature3),
        },
        {
          headers: { 'Content-Type': 'application/json' }
        }
      )
      setPrediction(res.data.price)
    } catch (err) {
      alert('Prediction failed. Check server.' + err)
    } finally {
      setLoading(false)
    }
  }

  return (
    <>
      <Header />
      <div className="predictPageBody">
        <div className="predictCard">
          <h1>🏡 Predict House Price</h1>
          <p>Enter details below to estimate the price using your trained model.</p>
          
          <label className="lockedModel" htmlFor="lockedModel">Using Model:</label>
          <select className="lockedModel" id="lockedModel" disabled value={modelType}>
            <option value="neural">Neural Network</option>
            <option value="random_forest">Random Forest Regressor</option>
          </select>

          <form onSubmit={handleSubmit}>
            <input
              name="feature1"
              placeholder="Square Footage"
              value={formData.feature1}
              onChange={handleChange}
              required
              type="number"
            />
            <input
              name="feature2"
              placeholder="Number of Bedrooms"
              value={formData.feature2}
              onChange={handleChange}
              required
              type="number"
            />
            <input
              name="feature3"
              placeholder="Number of Bathrooms"
              value={formData.feature3}
              onChange={handleChange}
              required
              type="number"
            />
            <button className="predictBtn" type="submit" disabled={loading}>
              {loading ? 'Predicting...' : 'Predict'}
            </button>
          </form>

          {prediction !== null && (
            <div className="result">
              <h3>Predicted Price: ${prediction.toFixed(2)}</h3>
            </div>
          )}
        </div>
      </div>
      <Footer />
    </>
  )
}
