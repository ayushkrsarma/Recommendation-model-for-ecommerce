import { useState } from 'react'
import './index.css'
import { Routes, Route, Router, BrowserRouter } from 'react-router-dom'

import Index from './pages/index'
import Product from './pages/product'


function AppX() {
  const [count, setCount] = useState(0)

  return (
    <Routes>
      <Route path="/" element={<Index />} />
      <Route path='product' element={<Product />} />
    </Routes>
  )
}


function App() {

  return (
    <BrowserRouter>
      <AppX />
    </BrowserRouter>
  )
}

export default App;
