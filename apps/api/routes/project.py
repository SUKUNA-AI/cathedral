from fastapi import APIRouter

router = APIRouter(
    prefix = "/project",
    tags = ["project"]
)

@router.get("")
async def get_project():
    return {
        "name": "Cathedral",
        "status": "building",
        "version": "0.1.0",
        "message": "Welcome to Cathedral API",
    }