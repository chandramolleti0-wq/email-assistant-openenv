from fastapi import FastAPI

app = FastAPI()

@app.post("/reset")
def reset():
    return {"status": "ok"}

@app.post("/step")
def step():
    return {"status": "step done"}