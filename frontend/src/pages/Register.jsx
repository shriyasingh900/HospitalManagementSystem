import React, { useState } from 'react'
import axios from 'axios'

const Register = () => {
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  const handleRegister = async (e) => {
    e.preventDefault()
    try {
      await axios.post('http://127.0.0.1:5000/register', { name, email, password })
      alert('Registration successful!')
    } catch (err) {
      alert('Registration failed')
    }
  }

  return (
    <div style={{ padding: 20 }}>
      <h2>Register</h2>
      <form onSubmit={handleRegister}>
        <input placeholder="Name" onChange={e => setName(e.target.value)} /><br />
        <input placeholder="Email" onChange={e => setEmail(e.target.value)} /><br />
        <input placeholder="Password" type="password" onChange={e => setPassword(e.target.value)} /><br />
        <button type="submit">Register</button>
      </form>
    </div>
  )
}

export default Register
