from fastapi import APIRouter, Depends

from app.dependencies.auth import get_current_user
from app.dependencies.rbac import require_roles
from app.utils.objectid import serialize_object_id
from app.services.user_service import update_user_role
from app.schemas.user import UserRoleUpdate

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/me")
def get_me(
    current_user=Depends(get_current_user)
):
    user = serialize_object_id(
        current_user.copy()
    )

    user.pop("password_hash", None)

    return user

@router.get("/admin-test")
def admin_test(
    current_user=Depends(
        require_roles("admin")
    )
):
    return {
        "message": "Admin access granted"
    }

@router.put("/{user_id}/role")
def change_user_role(
    user_id: str,
    role_data: UserRoleUpdate,
    current_user=Depends(
        require_roles("admin")
    )
):
    return update_user_role(
        user_id=user_id,
        role=role_data.role
    )