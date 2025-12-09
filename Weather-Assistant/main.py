from fastapi import FastAPI
import requests
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY = "4cec83d67e4429539ca7fee747aefe0d"

@app.get("/weather/{place}")
def get_weather(place: str):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={place}&appid={API_KEY}&units=metric"
    
    try:
        # Add a timeout so request doesn’t hang
        response = requests.get(url, timeout=5)
        r = response.json()
    except requests.exceptions.RequestException as e:
        # Handle network errors
        return {"error": f"Failed to fetch weather data: {str(e)}"}

    # Check if location exists
    if r.get("cod") != 200:
        return {"error": f"Location '{place}' not found."}

    # Return clean JSON
    return {
        "location": r["name"],
        "temperature": r["main"]["temp"],
        "humidity": r["main"]["humidity"],
        "weather": r["weather"][0]["description"]
    }

