from fastapi import APIRouter,status, HTTPException

router = APIRouter(
    prefix = "/events",
    tags = ["events"]
)

EVENTS = []

@router.get("")
async def get_events():
    return{
        "items": "EVENTS",
        "count": len(EVENTS)
    }
    
@router.post("", status_code=status.HTTP_201_CREATED)
async def create_events(event_data: dict):
    new_event_id = len(EVENTS) + 1
    event = {
        "id": new_event_id,
        "type": event_data.get("type", "unknown"),
        "source": event_data.get("source", "cathedral-api"),
        "message": event_data.get("message", ""),
        "payload": event_data.get("payload", {}),
    }
    
    EVENTS.append(event)
    
    return event


@router.get("/{event_id}")
async def get_event(event_id: int):
    for event in EVENTS:
        if event[id] == event_id:
            return event
        
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={
            "error": "event not found",
            "event_id": event_id
        }
    )
