from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.staff_profiles import StaffProfiles
from app.services.sessions import get_session
from app.services.get_user_data import get_current_user
from sqlmodel import select
from app.models.users import User
from app.models.staff_profiles import StaffProfiles

view_staff_router = APIRouter(
    prefix="/admin",
    tags=["admin"]
)

@view_staff_router.get("/view-staff")
async def view_staff(
    user_data = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):
    # Check administrator authorization
    if user_data.get("role") != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only administrators can view staff"
        )

    # Fetch all staff profiles from the database
    result = await session.execute(select(StaffProfiles))
    staff_profiles = result.scalars().all()

    staff_list = []

    for staff in staff_profiles:
        staff_list.append(
            {
                "staff_id" : str(staff.id),
                "user_id" : str(staff.user_id),
                "full name" : staff.user.full_name,
                "email" : staff.user.email,
                "is_active" : staff.user.is_active,
                "created_at" : staff.created_at,
                "is_available" : staff.is_available
            }
        )

    return {"staff_profiles": staff_list}
 

@view_staff_router.get("/view-staff/{email_id}")
async def view_staff_by_email(
    email_id: str,
    user_data=Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):
    # Check administrator authorization
    if user_data.get("role") != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only administrators can view staff"
        )

    # Filter StaffProfiles using its User relationship
    statement = select(StaffProfiles).where(
        StaffProfiles.user.has(User.email == email_id)
    )

    staff_profile = await session.scalar(statement)

    if not staff_profile:
        raise HTTPException(
            status_code=404,
            detail="Staff profile not found"
        )

    return {
        "staff_id": str(staff_profile.id),
        "user_id": str(staff_profile.user_id),
        "full_name": staff_profile.user.full_name,
        "email": staff_profile.user.email,
        "is_active": staff_profile.user.is_active,
        "created_at": staff_profile.created_at,
        "is_available": staff_profile.is_available
    }
