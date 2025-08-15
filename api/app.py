from fastapi import FastAPI
from pydantic import BaseModel
from xt_model.grids import ZoneGrid
from xt_model.model import XTBaseline

app = FastAPI(title="xT API", version="0.1.0")

grid = ZoneGrid(pitch_length=120, pitch_width=80, nx=12, ny=8)
model = XTBaseline(grid)

class PassRequest(BaseModel):
    start_x: float
    start_y: float
    end_x: float
    end_y: float

class RatePassResponse(BaseModel):
    d_xt: float
    start_zone: int
    end_zone: int

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/rate_pass", response_model=RatePassResponse)
def rate_pass(req: PassRequest):
    start_zone = grid.coord_to_zone(req.start_x, req.start_y)
    end_zone = grid.coord_to_zone(req.end_x, req.end_y)
    d_xt = model.delta_xt(start_zone, end_zone)
    return RatePassResponse(d_xt=d_xt, start_zone=start_zone, end_zone=end_zone)
