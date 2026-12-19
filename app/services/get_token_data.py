from app.dependency.Bearer import oauth2_scheme
from fastapi import Depends, HTTPException
from app.services.jwt import decode_token
from typing import Annotated

async def get_token_data(
        token : Annotated[str, Depends(oauth2_scheme)],
        bearer: str = Depends(oauth2_scheme)
    ):
    if not token or not bearer:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated"
        )

    payload = await decode_token(token)

    return payload


    
