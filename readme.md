# Video to Presentation Service

## Goal

Convert video content into markdown / Marp presentation.

## Implemented tasks

- SRS
- Backlog
- Use case diagram
- UI prototype
- 3 sequence diagrams
- Class diagram
- Mock classes
- Recognizer unit test
- Frame reading
- Presentation border selection
- REST API
- Docker container

## Run local prototype

```bash
python src/main.py


## Run REST API
 ```bash
cd src
uvicorn api_main:app --reload

# curl [in new terminal]
curl http://127.0.0.1:8000/
curl -X POST "http://127.0.0.1:8000/api/v1/videos" -H "Content-Type: application/json" -d "{\"filename\":\"video_test.mp4\"}"
curl http://127.0.0.1:8000/api/v1/videos
curl -X POST "http://127.0.0.1:8000/api/v1/presentations/generate" -H "Content-Type: application/json" -d "{\"video_id\":1}"


## Run tests
python -m unittest tests/test_recognizer.py