import asyncio
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

app = FastAPI()
DB: dict[int, dict] = {}          # fake database

class PlotIn(BaseModel):          # what the client sends
    city: str
    area_sqft: int = Field(gt=0)

class PlotOut(BaseModel):         # what you send back
    id: int
    city: str
    area_sqft: int

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/plots", response_model=PlotOut, status_code=201)
async def create_plot(plot: PlotIn):
    new_id = len(DB) + 1
    DB[new_id] = {"id": new_id, **plot.model_dump()}
    return DB[new_id]

@app.get("/plots/{plot_id}", response_model=PlotOut)
async def get_plot(plot_id: int):
    if plot_id not in DB:
        raise HTTPException(status_code=404, detail="plot not found")
    return DB[plot_id]

async def tokens():
    for t in ["Hello", " from", " stream"]:
        await asyncio.sleep(0.01)
        yield t

@app.get("/stream")
async def stream():
    return StreamingResponse(tokens(), media_type="text/plain")