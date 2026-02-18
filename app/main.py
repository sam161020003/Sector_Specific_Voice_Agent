from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.models import SearchRequest, EmailRequest
from app.tools.search_tool import perform_search
from app.tools.email_tool import send_email_notification

app = FastAPI(title="OmniServices Backend")

# Enable CORS for Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "OmniServices Backend is Running"}

@app.post("/get_live_info")
async def get_live_info_endpoint(request: SearchRequest):
    # Calls the function imported from tools/search_tool.py
    result_text = perform_search(request.query, request.sector)
    return {"result": result_text}

@app.post("/send_email")
async def send_email_endpoint(request: EmailRequest):
    # request.email comes from the model we just fixed
    return send_email_notification(request.email, request.name, request.subject, request.body)