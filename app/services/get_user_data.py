from app.services.get_token_data import get_token_data
from fastapi import Depends, HTTPException
from app.services.sessions import get_session
from app.models.users import User

async def get_current_user(
    token_data: dict = Depends(get_token_data),
    session = Depends(get_session)
):
    
    user_id = token_data.get("sub")

    if not user_id:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated"
        )

    user = await session.get(User, user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "id": user.id,
        "email": user.email,
        "full_name": user.full_name,
        "role": user.role,
        "is_active": user.is_active,
        "created_at": user.created_at,
    }
    