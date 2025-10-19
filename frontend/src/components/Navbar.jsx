import React from 'react'
import { Link } from 'react-router-dom'

const Navbar = () => {
  return (
    <nav style={{ padding: "10px", backgroundColor: "#007BFF", color: "white" }}>
      <Link to="/" style={{ color: "white", marginRight: "10px" }}>Login</Link>
      <Link to="/register" style={{ color: "white", marginRight: "10px" }}>Register</Link>
      <Link to="/admin" style={{ color: "white", marginRight: "10px" }}>Admin</Link>
      <Link to="/doctor" style={{ color: "white", marginRight: "10px" }}>Doctor</Link>
      <Link to="/patient" style={{ color: "white" }}>Patient</Link>
    </nav>
  )
}

export default Navbar
