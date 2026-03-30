from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import os

app = FastAPI(title="Video to Presentation Service")

VIDEOS = []
PRESENTATIONS = []

class VideoRequest(BaseModel):
    filename: str

class PresentationRequest(BaseModel):
    video_id: int

@app.get("/")
async def root():
    return {"message": "Hello World. Welcome to the API home page!"}

@app.get("/api/v1/videos")
async def get_videos():
    return VIDEOS

@app.post("/api/v1/videos")
async def add_video(req: VideoRequest):
    video_id = len(VIDEOS) + 1
    item = {"id": video_id, "filename": req.filename}
    VIDEOS.append(item)
    return item

@app.get("/api/v1/presentations")
async def get_presentations():
    return PRESENTATIONS

@app.post("/api/v1/presentations/generate")
async def generate_presentation(req: PresentationRequest):
    video = next((v for v in VIDEOS if v["id"] == req.video_id), None)
    if video is None:
        raise HTTPException(status_code=404, detail="Video not found")

    presentation_id = len(PRESENTATIONS) + 1
    result = {
        "id": presentation_id,
        "video_id": req.video_id,
        "output_file": f"presentation_{req.video_id}.md",
        "status": "generated"
    }
    PRESENTATIONS.append(result)
    return result

@app.get("/api/v1/presentations/{presentation_id}")
async def get_presentation(presentation_id: int):
    item = next((p for p in PRESENTATIONS if p["id"] == presentation_id), None)
    if item is None:
        raise HTTPException(status_code=404, detail="Presentation not found")
    return item