from typing import List, Optional
from pydantic import BaseModel


class ResourceCreate(BaseModel):
    name: str
    resource_type: str


class ResourceUpdate(BaseModel):
    name: Optional[str] = None
    resource_type: Optional[str] = None


class Resource(BaseModel):
    id: str
    name: str
    resource_type: str
    created_at: str
    updated_at: str


class PageMeta(BaseModel):
    total_items: int
    items_per_page: int
    total_pages: int
    current_page: int
    has_next: bool
    has_previous: bool


class ResourceListResponse(BaseModel):
    page: PageMeta
    items: List[Resource]