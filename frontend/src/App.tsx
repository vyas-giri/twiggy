import { useEffect, useState } from 'react'

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000'

type Health = { status: string; service: string; environment: string }

function App() {
  const [health, setHealth] = useState<Health | null>(null)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    fetch(`${API_BASE}/health`)
      .then((r) => {
        if (!r.ok) throw new Error(`HTTP ${r.status}`)
        return r.json() as Promise<Health>
      })
      .then(setHealth)
      .catch((e: Error) => setError(e.message))
  }, [])

  return (
    <main>
      <h1>Twiggy Genie</h1>
      <p className="muted">Order food safely through chat. Coming soon.</p>
      {health && (
        <div className="status ok">
          Backend reachable: <code>{health.service}</code> ({health.environment})
        </div>
      )}
      {error && (
        <div className="status err">
          Backend not reachable at <code>{API_BASE}</code>: {error}
        </div>
      )}
      {!health && !error && <div className="status">Checking backend…</div>}
    </main>
  )
}

export default App
