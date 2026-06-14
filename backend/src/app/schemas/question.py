"""Question and Category schemas."""
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field

from src.app.models.question import QuestionType, Difficulty, Specialty


# Category Schemas
class QuestionCategoryBase(BaseModel):
    """Base question category schema."""

    name: str = Field(..., max_length=100)
    description: str | None = None
    weight: int = Field(..., ge=0, le=100)
    display_order: int = Field(0, ge=0)
    is_active: bool = True


class QuestionCategoryCreate(QuestionCategoryBase):
    """Question category creation schema."""

    pass


class QuestionCategoryUpdate(QuestionCategoryBase):
    """Question category update schema."""

    pass


class QuestionCategoryInDB(QuestionCategoryBase):
    """Question category schema with database fields."""

    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        """Pydantic config."""

        from_attributes = True


class QuestionCategory(QuestionCategoryInDB):
    """Question category response schema."""

    pass


# Question Schemas
class QuestionBase(BaseModel):
    """Base question schema."""

    category_id: UUID
    q_type: QuestionType
    content: str = Field(..., min_length=1)
    options: dict | None = None  # For SINGLE/MULTIPLE: {"A": "Option A", "B": "Option B", ...}
    correct_answer: dict | None = None  # For SINGLE: {"value": "A"}, MULTIPLE: {"value": ["A", "B"]}
    scoring_rubric: dict | None = None  # For subjective: {"excellent": "...", "good": "...", ...}
    max_score: int = Field(..., gt=0)
    difficulty: Difficulty = Difficulty.MEDIUM
    target_specialties: list[Specialty] | None = None  # Target specialties for this question
    explanation: str | None = None
    display_order: int = Field(0, ge=0)
    is_active: bool = True


class QuestionCreate(QuestionBase):
    """Question creation schema."""

    pass


class QuestionUpdate(BaseModel):
    """Question update schema (partial update; all fields optional).

    update_question 서비스가 model_dump(exclude_unset=True)로 부분 업데이트를
    수행하므로, 보낸 필드만 갱신할 수 있도록 모든 필드를 선택적으로 정의한다.
    """

    category_id: UUID | None = None
    q_type: QuestionType | None = None
    content: str | None = Field(None, min_length=1)
    options: dict | None = None
    correct_answer: dict | None = None
    scoring_rubric: dict | None = None
    max_score: int | None = Field(None, gt=0)
    difficulty: Difficulty | None = None
    target_specialties: list[Specialty] | None = None
    explanation: str | None = None
    display_order: int | None = Field(None, ge=0)
    is_active: bool | None = None


class QuestionInDB(QuestionBase):
    """Question schema with database fields."""

    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        """Pydantic config."""

        from_attributes = True


class Question(QuestionInDB):
    """Question response schema."""

    pass


class QuestionPublic(BaseModel):
    """응시자/일반 조회용 문항 스키마. 정답·채점기준·해설을 노출하지 않는다."""

    id: UUID
    category_id: UUID
    q_type: QuestionType
    content: str
    options: dict | None = None
    max_score: int
    difficulty: Difficulty
    target_specialties: list[Specialty] | None = None
    display_order: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        """Pydantic config."""

        from_attributes = True


class QuestionPublicListResponse(BaseModel):
    """정답이 제거된 문항 목록 응답."""

    items: list[QuestionPublic]
    total: int
    skip: int
    limit: int


# Query schemas
class QuestionQuery(BaseModel):
    """Question query schema for filtering."""

    category_id: UUID | None = None
    q_type: QuestionType | None = None
    difficulty: Difficulty | None = None
    specialty: Specialty | None = None  # Filter by target specialty
    is_active: bool | None = None
    skip: int = Field(0, ge=0)
    limit: int = Field(100, ge=1, le=100)


class QuestionListResponse(BaseModel):
    """Paginated question list response."""

    items: list[Question]
    total: int
    skip: int
    limit: int
