from fastapi import APIRouter, Depends, Request

create_staff_router = APIRouter(
    prefix="/staff",
    tags=["staff"]
)

@create_staff_router.get("/new-staff")
async def new_staff(request: Request):
    