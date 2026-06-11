from fastapi import APIRouter, Depends, UploadFile, File, HTTPException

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
    delete_product,
    upload_product_pdf,
    get_product_pdf,
    preload_products
)

from app.services.file_upload_service import (
    upload_pdf_file
)

from app.dependencies.auth import (
    get_current_user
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
@router.post(
    "/upload-pdf/{product_id}"
)
def upload_pdf(
    product_id: str,
    file: UploadFile = File(...),
    current_user=Depends(
        get_current_user
    )
):
    return upload_product_pdf(
        product_id=product_id,
        file_bytes=file.file.read(),
        filename=file.filename,
        current_user=current_user
    )
@router.get(
    "/download/{product_id}"
)
def download_product_pdf(
    product_id: str
):
    return get_product_pdf(
        product_id=product_id
    )
@router.post(
    "/preload-products"
)
def preload_dummy_products(
    current_user=Depends(
        require_roles("admin")
    )
):
    return preload_products()