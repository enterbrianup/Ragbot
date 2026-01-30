from fastapi import FastAPI

app = FastAPI(title="Ragbot")

@app.get("/test")
async def test():
    return {"message": "Testing successfull"}

