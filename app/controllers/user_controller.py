from fastapi import APIRouter, HTTPException, status
from app.models.user_model import UserModel, UpdateUserModel
from app.services import user_service

router = APIRouter()

@router.post("/", response_description="Add new user", status_code=status.HTTP_201_CREATED)
async def create_user(user: UserModel):
    return await user_service.create_user(user)

@router.get("/", response_description="List all users")
async def get_users():
    return await user_service.get_all_users()

@router.get("/{id}", response_description="Get a single user")
async def get_user(id: str):
    user = await user_service.get_user_by_id(id)
    if user:
        return user
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User {id} not found")

@router.put("/{id}", response_description="Update a user")
async def update_user(id: str, user: UpdateUserModel):
    updated_user = await user_service.update_user(id, user)
    if updated_user:
        return updated_user
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User {id} not found")

@router.delete("/{id}", response_description="Delete a user")
async def delete_user(id: str):
    deleted = await user_service.delete_user(id)
    if deleted:
        return {"message": f"User {id} deleted successfully"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User {id} not found")
