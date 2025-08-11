# Trip Organizer

A simple LLM-based agent application to organize trips for users. The backend is built with FastAPI and the frontend is a simple HTML page.

## How to Run

### Backend
1. Open a terminal in the `backend` directory.
2. Run the backend server:
   
   ```cmd
   D:/Workspace/TripOrganizer/.venv/Scripts/python.exe -m uvicorn main:app --reload
   ```
   
   The API will be available at http://localhost:8000

### Frontend
1. Open `frontend/index.html` in your browser.
2. Fill in the trip details and submit the form.

## Next Steps
- Integrate a local LLM (e.g., via Ollama or llama.cpp) for city/itinerary suggestions.
- Integrate real APIs for flights and hotels.
- Improve frontend UI/UX.
