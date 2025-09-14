import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import {
  createBrowserRouter,
  RouterProvider,
} from "react-router-dom"

import Homepage from "/src/pages/Homepage.jsx"
import PredictPage from "/src/pages/PredictPage.jsx"

const mainRouter = createBrowserRouter([
  {
    path: "/",
    element: <Homepage />
  },
  {
    path: "/predict",
    element: <PredictPage />
  }
])

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <RouterProvider router={mainRouter} />
  </StrictMode>
)
