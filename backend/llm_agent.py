import requests

# This module provides a function to query a local LLM (e.g., Ollama) for city and itinerary suggestions.
# You can swap the endpoint or logic if you use a different local LLM.

OLLAMA_URL = "http://localhost:11434/api/generate"  # Default Ollama endpoint


def get_trip_plan_llm(destination_country: str, start_date: str, end_date: str, days: int) -> dict:
    # Dynamic prompt using user input, with strict JSON instructions
    prompt = (
        f"I want to visit {destination_country} from {start_date} to {end_date} (total {days} days). "
        "Suggest the best cities to visit for this duration and a day-by-day itinerary with top places in each city. "
        "Respond ONLY with valid JSON. Do not include any explanation or extra text. "
        "Use double quotes for all keys and string values. Do not use single quotes. "
        "Return a JSON object with keys: 'cities' (list of city names), 'itinerary' (list of days with city and places)."
    )
    payload = {
        "model": "llama3",  # Change to your local model name if needed
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=100)
        response.raise_for_status()
        result = response.json()
        # Log the raw Ollama API response for debugging
        print("Ollama raw response:", result)
        # Ollama returns the text in 'response' key
        import json as pyjson
        raw = result.get('response', '')
        try:
            # Try direct parse
            return pyjson.loads(raw)
        except Exception as parse_err:
            # Try to extract JSON object from the response
            import re
            match = re.search(r'\{.*\}', raw, re.DOTALL)
            if match:
                try:
                    return pyjson.loads(match.group(0))
                except Exception as parse_err2:
                    return {"error": f"Parse error: {parse_err2}", "raw_response": raw}
            return {"error": f"Parse error: {parse_err}", "raw_response": raw}
    except Exception as e:
        return {"error": str(e)}
