from typing import Annotated

from bson import ObjectId
from bson.errors import InvalidId

from fastapi import Depends, HTTPException, Request, status
from fastapi.security import OAuth2PasswordBearer

from jwt.exceptions import InvalidTokenError

from core.security import decode_access_token


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    request: Request
):

    try:
        payload = decode_access_token(token)

        user_id = payload.get("sub")

        if not user_id:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        object_id = ObjectId(user_id)

    except (InvalidTokenError, InvalidId, TypeError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    db = request.app.state.db

    user = await db.users.find_one({
        "_id": object_id
    })

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user