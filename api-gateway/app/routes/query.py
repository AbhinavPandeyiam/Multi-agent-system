from fastapi import APIRouter
from shared.schemas.request import UserQuery
from messaging.kafka.producer import publish_event

router = APIRouter()

@router.post("/query")
async def handle_query(query: UserQuery):
    publish_event("user_query", query.dict())
    return {"status": "accepted"}