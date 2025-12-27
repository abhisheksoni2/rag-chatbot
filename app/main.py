# from fastapi import FastAPI, UploadFile, HTTPException
# from fastapi.responses import StreamingResponse
# from pathlib import Path
# import tempfile

# from app.models import ChatRequest
# from app.streaming import token_generator
# from app.pdf import parse_pdf

# app = FastAPI()


# @app.post("/chat/stream")
# async def chat_stream(req: ChatRequest):
#     return StreamingResponse(
#         token_generator(req.session_id, req.message),
#         media_type="text/plain",
#     )


# @app.post("/upload/pdf")
# async def upload_pdf(file: UploadFile):
#     if file.content_type != "application/pdf":
#         raise HTTPException(status_code=400, detail="Only PDF supported")

#     with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
#         tmp.write(await file.read())
#         path = Path(tmp.name)

#     try:
#         parsed = parse_pdf(path)
#     except ValueError as e:
#         raise HTTPException(status_code=400, detail=str(e))
#     finally:
#         path.unlink(missing_ok=True)

#     return parsed

from fastapi import FastAPI, UploadFile, HTTPException, Form
from fastapi.responses import StreamingResponse
from pathlib import Path
import tempfile

from app.models import ChatRequest
from app.streaming import token_generator
from app.pdf import parse_pdf

app = FastAPI()

# In-memory session document store (thin layer)
# Justified: Agno session_state is attached at agent creation time
SESSION_DOCUMENTS: dict[str, str] = {}


@app.post("/chat/stream")
async def chat_stream(req: ChatRequest):
    try:
        return StreamingResponse(
            token_generator(
                session_id=req.session_id,
                prompt=req.message,
                document=SESSION_DOCUMENTS.get(req.session_id),
            ),
            media_type="text/plain",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/upload/pdf")
async def upload_pdf(
    session_id: str = Form(...),
    file: UploadFile = Form(...),
):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF supported")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
        path = Path(tmp.name)

    try:
        parsed = parse_pdf(path)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        path.unlink(missing_ok=True)

    # Store parsed document per session
    SESSION_DOCUMENTS[session_id] = parsed.text

    return {
        "pages": parsed.pages,
        "message": "PDF uploaded and indexed for this session",
    }
