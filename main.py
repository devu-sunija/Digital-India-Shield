from fastapi import FastAPI
import uvicorn

app = FastAPI()

# Enhanced Keyword List for Cybersecurity Context
KEYWORDS = [
    "border", "clash", "insurgents", "arrested", "threat", 
    "denies", "warns", "dead", "strike", "attack", "conflict",
    "reopening", "investment", "anti-junta", "drone", "protest", "scam"
]

@app.get("/analyze")
def analyze_news(query: str):
    query_low = query.lower()
    found_triggers = [word for word in KEYWORDS if word in query_low]
    
    # Calculate Score
    score = len(found_triggers) * 25
    score = min(score, 100) # Cap at 100
    
    # Determine Level
    level = "High" if score > 60 else "Medium" if score > 20 else "Low"
    
    return {
        "risk_score": score,
        "trigger_words": found_triggers,
        "threat_level": level,
        "themes": ["Geopolitical" if "border" in query_low else "Internal Security"]
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)