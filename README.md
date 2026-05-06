# ⛅ Weather Forecast & Alert Application

![Next.js](https://img.shields.io/badge/Next.js-14-black)
![Tailwind](https://img.shields.io/badge/Tailwind_CSS-38B2AC?logo=tailwind-css&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?logo=fastapi&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-green)

## 📌 Project Overview
The **Weather Forecast & Alert Application** is a full-stack, industry-standard pipeline. It features a Python FastAPI backend that ingests and processes live data from the Open-Meteo API, and a beautiful, responsive Next.js frontend dashboard with Recharts and interactive Leaflet maps.

## 🚨 Problem Statement & Industry Relevance
People and businesses often miss sudden weather changes because they forget to check forecasts. This project solves that by transforming a "pull" model into an automated monitoring dashboard with actionable alerts.
* **Industry Applications:** Used extensively in **Logistics**, **Agriculture**, and **Event Planning** to mitigate risk and reduce downtime.

## ✨ Features
1. **Live API Integration:** Fetches real-time JSON data from the Open-Meteo API.
2. **Rule-Based Alert Engine (FastAPI):** Automatically detects extreme weather conditions (Heatwaves, Storms, High Winds).
3. **Data Processing:** Utilizes Pandas to structure time-series forecast data.
4. **Next.js Dashboard:** Built with App Router and Tailwind CSS.
5. **Interactive Visualization:** Uses Recharts for temperature/rain trends and React-Leaflet for location mapping.

## 🛠️ Tech Stack
*   **Frontend:** Next.js (TypeScript), Tailwind CSS, Recharts, React-Leaflet, Lucide React
*   **Backend:** Python 3.8+, FastAPI, Uvicorn, Pandas, Requests
*   **API Provider:** Open-Meteo (No API key required)

## 📁 Folder Structure
```text
Weather-Forecast-Alert-Application/
├── frontend/             # Next.js App (React, Tailwind, Recharts)
├── docs/                 # Detailed comprehensive guide
├── api.py                # FastAPI backend server
├── main.py               # Local CLI fallback and testing script
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```

## 🚀 How to Run

### 1. Start the Backend (FastAPI)
Open a terminal in the root directory:
```bash
pip install -r requirements.txt
python -m uvicorn api:app --reload
```
*The backend will run on `http://127.0.0.1:8000`*

### 2. Start the Frontend (Next.js)
Open a **new** terminal in the root directory:
```bash
cd frontend
npm install
npm run dev
```
*The dashboard will run on `http://localhost:3000`*

## 🧠 Learning Outcomes
*   Building a decoupled architecture (FastAPI Backend + Next.js Frontend).
*   Integrating external REST APIs and handling HTTP requests.
*   Parsing and manipulating complex nested JSON data using Pandas.
*   Generating interactive React data visualizations using Recharts.
*   Implementing responsive and modern UI using Tailwind CSS.
