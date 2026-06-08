from fastapi import APIRouter, Depends

from app.dependencies.rbac import require_roles
from app.schemas.product import (
    ProductCreate,
    ProductResponse,
    ProductUpdate
)
from app.services.product_service import (
    create_product,
    get_all_products,
    get_product_by_id,
    update_product,
    delete_product
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post(
    "",
    response_model=ProductResponse
)
def create_new_product(
    product: ProductCreate,
    current_user=Depends(
        require_roles("seller")
    )
):
    return create_product(
        product=product,
        current_user=current_user
    )
@router.get(
    "",
    response_model=list[ProductResponse]
)
def get_products():
    return get_all_products()

@router.get(
    "/{product_id}",
    response_model=ProductResponse
)
def get_product(
    product_id: str
):
    return get_product_by_id(
        product_id
    )
@router.put(
    "/{product_id}",
    response_model=ProductResponse
)
def update_existing_product(
    product_id: str,
    product: ProductUpdate,
    current_user=Depends(
        require_roles("seller")
    )
):
    return update_product(
        product_id=product_id,
        product_data=product,
        current_user=current_user
    )

@router.delete(
    "/{product_id}"
)
def delete_existing_product(
    product_id: str,
    current_user=Depends(
        require_roles("seller")
    )
):
    return delete_product(
        product_id=product_id,
        current_user=current_user
    )
