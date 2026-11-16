
from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# -----------------
# Enums
# -----------------

class TaskType(str, Enum):
    EPIC = "EPIC"
    STORY = "STORY"
    TASK = "TASK"
    BUG = "BUG"


class TaskStatus(str, Enum):
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"


# -----------------
# User
# -----------------

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8)
    full_name: str | None = None
    phone: str | None = None


class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=3, max_length=50)
    email: EmailStr | None = None
    full_name: str | None = None
    phone: str | None = None


class UserRoleAssign(BaseModel):
    role_id: int


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    full_name: str | None
    phone: str | None
    is_active: bool
    role_id: int | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class UserWithRoleResponse(UserResponse):
    role: "RoleResponse | None" = None


class UserStatusResponse(BaseModel):
    id: int
    username: str
    is_active: bool
    message: str


# -----------------
# Role
# -----------------

class RoleResponse(BaseModel):
    id: int
    name: str
    description: str | None

    model_config = ConfigDict(from_attributes=True)


# -----------------
# Project
# -----------------

class ProjectCreate(BaseModel):
    name: str = Field(min_length=3, max_length=150)
    description: str | None = None


class ProjectUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=150)
    description: str | None = None


class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# -----------------
# Task
# -----------------

class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    description: str | None = None
    task_type: TaskType
    project_id: int
    assigned_to: int


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=255)
    description: str | None = None
    task_type: TaskType | None = None
    status: TaskStatus | None = None
    assigned_to: int | None = None


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    task_type: TaskType
    status: TaskStatus
    project_id: int
    assigned_to: int
    created_by: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# -----------------
# Comment
# -----------------

class CommentCreate(BaseModel):
    content: str = Field(min_length=1)


class CommentUpdate(BaseModel):
    content: str = Field(min_length=1)


class CommentResponse(BaseModel):
    id: int
    content: str
    task_id: int
    created_by: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# -----------------
# Role
# -----------------

class RoleBase(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    description: str | None = None


class RoleCreate(RoleBase):
    pass


class RoleUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=50)
    description: str | None = None


class RoleResponse(RoleBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


# -----------------
# Permission
# -----------------

class PermissionBase(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = None


class PermissionCreate(PermissionBase):
    pass


class PermissionUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = None


class PermissionResponse(PermissionBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


# -----------------
# Role - Permission Mapping
# -----------------

class RolePermissionAssign(BaseModel):
    permission_ids: list[int]


class RolePermissionResponse(BaseModel):
    role_id: int
    permissions: list[PermissionResponse]
