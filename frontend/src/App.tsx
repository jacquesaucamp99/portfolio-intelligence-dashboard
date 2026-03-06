// This is the main application component for the Portfolio Intelligence Dashboard frontend.
// Can access it by running 'npm run dev' and navigating to http://localhost:5173 in the browser.
// It uses React for the UI and Tailwind CSS for styling. 

import { useEffect, useState } from "react"

type Benchmark = {
  id: string
  code: string
  name: string
  description: string
}

function App() {
  // State variables to hold benchmark data, loading status, and error messages.
  const [benchmarks, setBenchmarks] = useState<Benchmark[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  // useEffect hook to load benchmarks from the API when the component mounts. 
  useEffect(() => {
    const loadBenchmarks = async () => {
      try {
        // Fetch benchmark data from the API endpoint defined in the environment variable.
        const response = await fetch(`${import.meta.env.VITE_API_BASE_URL}/benchmarks`)
        if (!response.ok) {
          throw new Error('Failed to load benchmarks')
        }
        const data = await response.json()
        setBenchmarks(data)
      } 
      catch (err) {
        setError(err instanceof Error ? err.message : 'Unknown error')
      } 
      finally {
        // Set loading to false after the fetch operation is complete, regardless of success or failure.
        setLoading(false)
      }
    }

    loadBenchmarks()
  }, [])

  return (
    // The main structure of the application, including a header and a section to display the list of benchmarks.s
    <div className="min-h-screen bg-[#0b1020] text-white">
      <main className="mx-auto max-w-5xl p-8">
        <h1 className="text-3xl font-bold">Portfolio Intelligence Dashboard</h1>
        <p className="mt-2 text-slate-400">Frontend and backend integration test</p>

        <section className="mt-8 rounded-2xl border border-white/10 bg-white/5 p-6">
          <h2 className="text-xl font-semibold">Available Benchmarks</h2>

          {loading && <p className="mt-4 text-slate-400">Loading...</p>}
          {error && <p className="mt-4 text-red-400">{error}</p>}

          {!loading && !error && (
            <ul className="mt-4 space-y-3">
              {benchmarks.map((benchmark) => (
                <li key={benchmark.id} className="rounded-xl border border-white/10 p-4">
                  <div className="font-semibold">{benchmark.code}</div>
                  <div className="text-slate-300">{benchmark.name}</div>
                  <div className="text-sm text-slate-500">{benchmark.description}</div>
                </li>
              ))}
            </ul>
          )}
        </section>
      </main>
    </div>
  )
}

export default App