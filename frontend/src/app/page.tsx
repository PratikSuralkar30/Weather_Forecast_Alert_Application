'use client'

import { useEffect, useState } from 'react'
import { LineChart, Line, AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts'
import { AlertTriangle, MapPin, Wind, Droplets, ThermometerSun } from 'lucide-react'
import dynamic from 'next/dynamic'

// Dynamically import MapComponent to prevent SSR issues with Leaflet
const MapComponent = dynamic(() => import('@/components/MapComponent'), { ssr: false })

export default function Home() {
  const [data, setData] = useState<any>(null)
  const [loading, setLoading] = useState(true)
  const [lat, setLat] = useState(28.6139)
  const [lon, setLon] = useState(77.2090)

  // Pre-defined cities
  const cities = [
    { name: "New Delhi, India", lat: 28.6139, lon: 77.2090 },
    { name: "New York, USA", lat: 40.7128, lon: -74.0060 },
    { name: "London, UK", lat: 51.5074, lon: -0.1278 },
    { name: "Tokyo, Japan", lat: 35.6762, lon: 139.6503 }
  ]

  const fetchData = async () => {
    setLoading(true)
    try {
      // In a real production app, the FastAPI backend URL would be an environment variable.
      // For this local demo, we point to localhost:8000
      const res = await fetch(`http://127.0.0.1:8000/api/weather?lat=${lat}&lon=${lon}`)
      const json = await res.json()
      setData(json)
    } catch (error) {
      console.error("Failed to fetch weather data. Make sure FastAPI is running.", error)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchData()
  }, [lat, lon])

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 p-6 md:p-12 font-sans">
      <div className="max-w-6xl mx-auto space-y-8">
        
        {/* Header Section */}
        <header className="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div>
            <h1 className="text-3xl font-bold tracking-tight text-slate-800">Weather Dashboard</h1>
            <p className="text-slate-500">Real-time forecast & automated alerts</p>
          </div>
          <div className="flex items-center gap-3 bg-white p-2 rounded-lg shadow-sm border border-slate-200">
            <MapPin className="text-blue-500 w-5 h-5 ml-2" />
            <select 
              className="bg-transparent text-sm font-medium focus:outline-none pr-4"
              onChange={(e) => {
                const [newLat, newLon] = e.target.value.split(',')
                setLat(parseFloat(newLat))
                setLon(parseFloat(newLon))
              }}
            >
              {cities.map((city) => (
                <option key={city.name} value={`${city.lat},${city.lon}`}>{city.name}</option>
              ))}
            </select>
          </div>
        </header>

        {loading ? (
          <div className="flex h-64 items-center justify-center">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
          </div>
        ) : !data ? (
          <div className="p-6 bg-red-50 text-red-600 rounded-xl border border-red-200">
            <h3 className="font-bold flex items-center gap-2"><AlertTriangle /> Connection Error</h3>
            <p>Could not connect to the FastAPI backend. Please ensure you are running <code>python api.py</code> in a separate terminal.</p>
          </div>
        ) : (
          <>
            {/* Alerts Section */}
            {data.alerts && data.alerts.length > 0 && (
              <div className="flex flex-col gap-3">
                {data.alerts.map((alert: any, i: number) => (
                  <div key={i} className={`p-4 rounded-xl border flex items-center gap-4 shadow-sm
                    ${alert.severity === 'CRITICAL' ? 'bg-red-50 border-red-200 text-red-800' : 'bg-orange-50 border-orange-200 text-orange-800'}`}>
                    <AlertTriangle className="w-6 h-6 flex-shrink-0" />
                    <div>
                      <h4 className="font-bold uppercase text-sm tracking-wider">{alert.code}</h4>
                      <p className="text-sm opacity-90">{alert.message}</p>
                    </div>
                  </div>
                ))}
              </div>
            )}

            {/* Current Weather & Map Grid */}
            <div className="grid md:grid-cols-3 gap-6">
              {/* Current Weather Card */}
              <div className="bg-white rounded-2xl p-6 shadow-sm border border-slate-200 flex flex-col justify-between">
                <div>
                  <h2 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-6">Current Conditions</h2>
                  <div className="flex items-center gap-4">
                    <ThermometerSun className="w-12 h-12 text-orange-500" />
                    <span className="text-5xl font-black">{data.current.temperature}°</span>
                  </div>
                </div>
                <div className="mt-8 grid grid-cols-2 gap-4">
                  <div className="flex items-center gap-2 text-slate-600">
                    <Wind className="w-5 h-5 text-blue-400" />
                    <span className="font-medium">{data.current.windspeed} km/h</span>
                  </div>
                  <div className="flex items-center gap-2 text-slate-600">
                    <Droplets className="w-5 h-5 text-blue-400" />
                    <span className="font-medium">Live Data</span>
                  </div>
                </div>
              </div>

              {/* Map Card */}
              <div className="md:col-span-2 bg-white rounded-2xl p-6 shadow-sm border border-slate-200">
                <h2 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-4">Location Map</h2>
                <MapComponent lat={lat} lon={lon} />
              </div>
            </div>

            {/* Charts Grid */}
            <div className="grid md:grid-cols-2 gap-6">
              {/* Temperature Chart */}
              <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-200">
                <h2 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-6">48-Hour Temperature Trend</h2>
                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <LineChart data={data.chart_data}>
                      <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#e2e8f0" />
                      <XAxis dataKey="time" stroke="#94a3b8" fontSize={12} tickLine={false} axisLine={false} />
                      <YAxis stroke="#94a3b8" fontSize={12} tickLine={false} axisLine={false} tickFormatter={(val) => `${val}°`} />
                      <Tooltip 
                        contentStyle={{ borderRadius: '8px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
                        formatter={(value: any) => [`${value}°C`, 'Temperature']}
                      />
                      <Line type="monotone" dataKey="temperature_2m" stroke="#f97316" strokeWidth={3} dot={false} activeDot={{ r: 6 }} />
                    </LineChart>
                  </ResponsiveContainer>
                </div>
              </div>

              {/* Rain Probability Chart */}
              <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-200">
                <h2 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-6">Rain Probability & Wind</h2>
                <div className="h-64">
                  <ResponsiveContainer width="100%" height="100%">
                    <AreaChart data={data.chart_data}>
                      <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#e2e8f0" />
                      <XAxis dataKey="time" stroke="#94a3b8" fontSize={12} tickLine={false} axisLine={false} />
                      <YAxis stroke="#94a3b8" fontSize={12} tickLine={false} axisLine={false} tickFormatter={(val) => `${val}%`} />
                      <Tooltip 
                        contentStyle={{ borderRadius: '8px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
                      />
                      <Area type="monotone" dataKey="precipitation_probability" stroke="#3b82f6" fill="#eff6ff" strokeWidth={2} name="Rain Prob (%)" />
                      <Area type="monotone" dataKey="wind_speed_10m" stroke="#cbd5e1" fill="transparent" strokeWidth={2} name="Wind (km/h)" />
                    </AreaChart>
                  </ResponsiveContainer>
                </div>
              </div>
            </div>

          </>
        )}
      </div>
    </div>
  )
}
