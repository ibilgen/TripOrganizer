
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
from datetime import datetime

from llm_agent import get_trip_plan_llm
from external_api import search_flights, search_hotels

app = FastAPI()

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TripRequest(BaseModel):
    start_location: str
    destination_country: str
    start_date: str
    end_date: str


@app.post("/plan_trip")
async def plan_trip(request: TripRequest):
    # Calculate number of days
    try:
        start = datetime.strptime(request.start_date, "%Y-%m-%d")
        end = datetime.strptime(request.end_date, "%Y-%m-%d")
        days = (end - start).days + 1
    except Exception:
        days = 1

    # 1. Use LLM to determine cities and itinerary
    llm_result = get_trip_plan_llm(request.destination_country, request.start_date, request.end_date, days)
    cities = llm_result.get("cities", [])
    itinerary = llm_result.get("itinerary", [])


    # 2. Search for flights (real API or mock)
    flights = []
    if cities:
        flights = search_flights(request.start_location, cities[0], request.start_date)
    else:
        flights = search_flights(request.start_location, request.destination_country, request.start_date)

    # 3. Search for hotels (real API or mock)
    hotels = []
    for city in cities:
        hotels.extend(search_hotels(city, request.start_date, request.end_date))

    response = {
        "cities": cities,
        "flights": flights,
        "hotels": hotels,
        "itinerary": itinerary,
        "llm_error": llm_result.get("error")
    }
    return response
