from fastapi import APIRouter, Depends
from pydantic.v1 import BaseModel

from app.dependencies.auth import (
    get_current_user
)

from app.schemas.cart import (
    CartAdd,
    CartResponse,
)

from app.services.cart_service import (
    add_to_cart,
    get_cart,
    remove_cart_item,
    update_cart_item
)

from app.schemas.cart import (
    CartAdd,
    CartUpdate,
    CartResponse
)

from app.services.cart_service import (
    add_to_cart,
    get_cart,
    update_cart_item
)

router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


@router.post(
    "",
    response_model=CartResponse
)
def add_item_to_cart(
    cart_item: CartAdd,
    current_user=Depends(
        get_current_user
    )
):
    return add_to_cart(
        cart_item=cart_item,
        current_user=current_user
    )

@router.get(
    "",
    response_model=list[CartResponse]
)
def view_cart(
    current_user=Depends(
        get_current_user
    )
):
    return get_cart(
        current_user=current_user
    )

@router.put(
    "/{product_id}",
    response_model=CartResponse
)
def update_cart(
    product_id: str,
    cart_data: CartUpdate,
    current_user=Depends(
        get_current_user
    )
):
    return update_cart_item(
        product_id=product_id,
        cart_data=cart_data,
        current_user=current_user
    )
@router.delete(
    "/{product_id}"
)
def delete_cart_item(
    product_id: str,
    current_user=Depends(
        get_current_user
    )
):
    return remove_cart_item(
        product_id=product_id,
        current_user=current_user
    )