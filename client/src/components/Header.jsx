import { Link } from "react-router-dom"
import '/src/styles/Header.css'

export default function Header() {
  return (
    <header className="headerBody">
      <div className="headerTitle">
        <h3>🏡 PricePredict</h3>
      </div>
      <ul>
        <li><Link to="/">Home</Link></li>
        <li><Link to="/predict">Predict</Link></li>
      </ul>
    </header>
  )
}
