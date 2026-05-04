from fastapi import FastAPI,Request

app = FastAPI()

events = []

@app.get("/")
def home():
    return {
        "message" : "Server Working"
    }

@app.post("/webhook")
async def get_webhook_data(requeust : Request):
    try:
        payload = await requeust.json()
    except Exception:
        return{ "error":"Invalid or empty JSON"}
    
    events.append(payload)

    print("Received Event:", payload.get("action","push"))

    return {"status" : "Received"}

@app.get("/events")
def get_events():
    return {
        "total events " : len(events),"data":events
    }