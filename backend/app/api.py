from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

#allowed frontend URLs
origins = ["http://localhost:3000", "localhost:3000"]

#adds CORS middleware to the app
    #only allow reqs from URLs in origins
    #allow cookies & auth headers to be sent
    #allow all HTTP methods (GET,POST,PUT,DELETE,etc) and headers
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

#get route
@app.get("/", tags=["root"])
async def read_root() -> dict:
    return {"message": "Welcome to the Photo Analytics FASTAPI!"}