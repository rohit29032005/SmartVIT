# #middeleware for acing the cors issue
# from fastapi.middleware.cors import CORSMiddleware

# # CORS middleware
# origins = [
#     "http://127.0.0.1:5500",
#     "http://localhost:5500",
#     # agar multiple frontends hain, unko bhi add kar sakte ho
# ]

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # sabhi origins ko allow kar raha hai, production mein specific origins use karo
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# #middeleware for acing the cors issue shuuting down


# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from utils import get_best_matches

# app = FastAPI(title="VIT Smart Chatbot API")

# # Request model
# class ChatQuery(BaseModel):
#     query: str

# # Health check endpoint
# @app.get("/")
# def root():
#     return {"message": "VIT Smart Chatbot API is running!"}

# # Chat endpoint
# @app.post("/chat")
# def chat(query_data: ChatQuery):
#     if not query_data.query:
#         raise HTTPException(status_code=400, detail="Query cannot be empty")
    
#     results = get_best_matches(query_data.query)
    
#     return {"query": query_data.query, "results": results}
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from utils import get_best_matches

# 1️⃣ FastAPI instance
app = FastAPI(title="VIT Smart Chatbot API")

# 2️⃣ CORS middleware (allow any frontend temporarily)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ya "http://127.0.0.1:5500" agar specific chahiye
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3️⃣ Request model
class ChatQuery(BaseModel):
    query: str

# 4️⃣ Health check endpoint
@app.get("/")
def root():
    return {"message": "VIT Smart Chatbot API is running!"}

# 5️⃣ Chat endpoint
@app.post("/chat")
def chat(query_data: ChatQuery):
    if not query_data.query:
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    results = get_best_matches(query_data.query)
    return {"query": query_data.query, "results": results}

