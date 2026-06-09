from fastapi import (
    APIRouter,
    Depends,
)

from app.dependencies.auth import (
    get_current_user,
)

from app.dependencies.rbac import require_roles
from app.schemas.order import (
    OrderResponse,
    OrderStatusUpdate,
)

from app.services.order_service import (
    create_order,
    get_my_orders,
    get_order_by_id,
    update_order_status
)

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post(
    "",
    response_model=OrderResponse
)
def place_order(
    current_user=Depends(
        get_current_user
    )
):
    return create_order(
        current_user=current_user
    )
@router.get(
    "",
    response_model=list[OrderResponse]
)
def get_orders(
    current_user=Depends(
        get_current_user
    )
):
    return get_my_orders(
        current_user=current_user
    )
@router.get(
    "/{order_id}",
    response_model=OrderResponse
)
def get_order(
    order_id: str,
    current_user=Depends(
        get_current_user
    )
):
    return get_order_by_id(
        order_id=order_id,
        current_user=current_user
    )
@router.put(
    "/{order_id}",
    response_model=OrderResponse
)
def update_order(
    order_id: str,
    order_status: OrderStatusUpdate,
    current_user=Depends(
        require_roles(
            "admin",
            "seller"
        )
    )
):
    return update_order_status(
        order_id=order_id,
        status=order_status.status,
        current_user=current_user
    )