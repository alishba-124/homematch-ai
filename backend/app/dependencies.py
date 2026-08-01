from fastapi import Header, HTTPException, status


async def get_client_id(x_client_id: str | None = Header(default=None)) -> str:
    """Anonymous device/browser identifier used to scope favorites.

    The frontend generates a random UUID on first visit, stores it in
    localStorage, and sends it on every request. No accounts/auth needed.
    """
    if not x_client_id or not x_client_id.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Missing X-Client-Id header.",
        )
    return x_client_id.strip()


async def get_optional_client_id(x_client_id: str | None = Header(default=None)) -> str | None:
    return x_client_id.strip() if x_client_id and x_client_id.strip() else None
