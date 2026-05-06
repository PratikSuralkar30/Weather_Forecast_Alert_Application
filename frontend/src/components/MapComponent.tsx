'use client'

import { MapContainer, TileLayer, Marker, Popup, useMap } from 'react-leaflet'
import 'leaflet/dist/leaflet.css'
import L from 'leaflet'
import { useEffect } from 'react'

// Fix missing marker icons in Next.js
delete (L.Icon.Default.prototype as any)._getIconUrl
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon-2x.png',
  iconUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon.png',
  shadowUrl: 'https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png',
})

function MapUpdater({ lat, lon }: { lat: number, lon: number }) {
  const map = useMap()
  useEffect(() => {
    map.flyTo([lat, lon], 10)
  }, [lat, lon, map])
  return null
}

export default function MapComponent({ lat, lon }: { lat: number, lon: number }) {
  return (
    <div className="h-[300px] w-full rounded-xl overflow-hidden border border-slate-200">
      <MapContainer center={[lat, lon]} zoom={10} scrollWheelZoom={false} className="h-full w-full">
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />
        <MapUpdater lat={lat} lon={lon} />
        <Marker position={[lat, lon]}>
          <Popup>Selected Location</Popup>
        </Marker>
      </MapContainer>
    </div>
  )
}
