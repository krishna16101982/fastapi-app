from fastapi import APIRouter, HTTPException
from app.models.models import Item
from app.schemas.schemas import ItemCreate, ItemUpdate
from app.crud.crud import create_item, get_item, update_item, delete_item

router = APIRouter()

@router.post("/", response_model=Item)
async def create_item_endpoint(item: ItemCreate):
    db_item = await create_item(item)
    if not db_item:
        raise HTTPException(status_code=400, detail="Item could not be created")
    return db_item

@router.get("/{item_id}", response_model=Item)
async def read_item(item_id: int):
    db_item = await get_item(item_id)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item

@router.put("/{item_id}", response_model=Item)
async def update_item_endpoint(item_id: int, item: ItemUpdate):
    db_item = await update_item(item_id, item)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item

@router.delete("/{item_id}", response_model=dict)
async def delete_item_endpoint(item_id: int):
    result = await delete_item(item_id)
    if not result:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"detail": "Item deleted successfully"}