from datetime import datetime
from uuid import uuid4

from fastapi import APIRouter, HTTPException, Query

from resource_catalog_service.schemas import (
    PageMeta,
    Resource,
    ResourceCreate,
    ResourceListResponse,
    ResourceUpdate,
)
from resource_catalog_service.store import resources

router = APIRouter()


def _now_iso() -> str:
    return datetime.utcnow().isoformat()


def _invalid_pagination(message: str) -> None:
    raise HTTPException(
        status_code=400,
        detail={
            "error": {
                "code": "INVALID_PAGINATION",
                "message": message,
            }
        },
    )


@router.post("/catalog/v1/resources", status_code=201)
def create_resource(payload: ResourceCreate):
    resource_id = str(uuid4())
    now = datetime.utcnow().isoformat()

    resource = {
        "id": resource_id,
        "name": payload.name,
        "resource_type": payload.resource_type,
        "created_at": now,
        "updated_at": now,
    }

    resources[resource_id] = resource
    return {"data": resource}


@router.get("/catalog/v1/resources", response_model=ResourceListResponse)
def list_resources(
    _page: int = Query(1),
    _items_per_page: int = Query(10),
):
    if _page < 1:
        _invalid_pagination("_page must be a valid integer >= 1")

    if _items_per_page < 1:
        _invalid_pagination("_items_per_page must be a valid integer >= 1")

    all_items = list(resources.values())
    total_items = len(all_items)

    items_per_page = _items_per_page
    current_page = _page

    total_pages = (
        (total_items + items_per_page - 1) // items_per_page if total_items else 0
    )

    start = (current_page - 1) * items_per_page
    end = start + items_per_page
    page_items = all_items[start:end]

    return ResourceListResponse(
        page=PageMeta(
            total_items=total_items,
            items_per_page=items_per_page,
            total_pages=total_pages,
            current_page=current_page,
            has_next=current_page < total_pages,
            has_previous=current_page > 1,
        ),
        items=page_items,
    )


@router.get("/catalog/v1/resources/{resource_id}")
def get_resource(resource_id: str):
    if resource_id not in resources:
        raise HTTPException(
            status_code=404,
            detail={
                "error": {
                    "code": "RESOURCE_NOT_FOUND",
                    "message": f"No resource found with id '{resource_id}'",
                }
            },
        )

    return {"data": resources[resource_id]}


@router.patch("/catalog/v1/resources/{resource_id}")
def update_resource(resource_id: str, payload: ResourceUpdate):
    if resource_id not in resources:
        raise HTTPException(
            status_code=404,
            detail={
                "error": {
                    "code": "RESOURCE_NOT_FOUND",
                    "message": f"No resource found with id '{resource_id}'",
                }
            },
        )

    resource = resources[resource_id]

    if payload.name is not None:
        resource["name"] = payload.name
    if payload.resource_type is not None:
        resource["resource_type"] = payload.resource_type

    resource["updated_at"] = _now_iso()
    resources[resource_id] = resource

    return {"data": resource}


@router.delete("/catalog/v1/resources/{resource_id}", status_code=204)
def delete_resource(resource_id: str):
    if resource_id not in resources:
        raise HTTPException(
            status_code=404,
            detail={
                "error": {
                    "code": "RESOURCE_NOT_FOUND",
                    "message": f"No resource found with id '{resource_id}'",
                }
            },
        )

    del resources[resource_id]
    return None