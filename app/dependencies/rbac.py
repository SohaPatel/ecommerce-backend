from fastapi import Depends, HTTPException

from app.dependencies.auth import get_current_user


def require_roles(*allowed_roles):
    def role_checker(
        current_user=Depends(get_current_user)
    ):
        user_role = current_user["role"]

        # Admin override
        if user_role == "admin":
            return current_user

        if user_role not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail="Permission denied"
            )

        return current_user

    return role_checker