import { useState } from 'react'
import './App.css'

function App() {
  const [userInput, setUserInput] = useState('')
  const [response, setResponse] = useState(null)

  async function handleSubmit(e) {
    e.preventDefault();

    const formData = new FormData(e.target);
    const rawInput = formData.get('user-input') as string || '';
    const tuples = rawInput
      .trim()
      .split('\n')
      .filter(line => line.trim() !== '')
      .map(line => line.split(',').map(el => el.trim()));

    try {
      const res = await fetch('http://127.0.0.1:5000/to_items', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(tuples)
      });

      setUserInput(JSON.stringify(tuples));

      if (!res.ok) {
        throw new Error(`HTTP error: ${res.status}`);
      }

    const data = await res.json();

    setResponse(data);

    } catch (error) {
      console.error('Failed to contact Flask API:', error);
    }
  }

  return (
    <div className="form-wrapper"><form method="post" onSubmit={handleSubmit} className="main-form">
      <label htmlFor="user-input" className="input-box">Input: </label>
      <textarea name="user-input" rows="4" cols="50" className="textarea"></textarea>
      <button type="submit" className="submit-button">Submit</button>
    </form><div className="response">{response && JSON.stringify(response, null, 2)}</div></div>
  )

}

export default App
