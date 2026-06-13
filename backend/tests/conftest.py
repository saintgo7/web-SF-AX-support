"""Pytest configuration and fixtures."""
import uuid
import pytest
from uuid import uuid4
from typing import AsyncGenerator, Generator
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.pool import StaticPool
from sqlalchemy.ext.compiler import compiles
from sqlalchemy.dialects.postgresql import UUID, JSONB
from httpx import AsyncClient, ASGITransport
from fastapi import FastAPI


# PostgreSQL 전용 타입(UUID/JSONB)을 SQLite 테스트에서 컴파일 가능하도록 매핑한다.
# 운영 모델 정의는 건드리지 않고 테스트 다이얼렉트에서만 렌더링을 대체한다.
@compiles(UUID, "sqlite")
def _compile_uuid_sqlite(element, compiler, **kw):  # noqa: ANN001
    return "CHAR(32)"


@compiles(JSONB, "sqlite")
def _compile_jsonb_sqlite(element, compiler, **kw):  # noqa: ANN001
    return "JSON"


# DDL 렌더링만 우회하면 SQLite에서 bind/result 값 변환이 깨진다.
# 운영 코드는 JWT의 sub(문자열 UUID)를 UUID 컬럼에 직접 바인딩하는데,
# postgresql UUID 타입의 기본 SQLite 프로세서는 입력이 uuid.UUID 객체라고 가정해
# 문자열에 .hex를 호출하다 'str' object has no attribute 'hex'로 실패한다.
# 테스트 다이얼렉트(sqlite)에서만 프로세서를 교체해 문자열/객체 양쪽을 동일한
# 32자리 hex로 정규화한다. 운영(postgresql) 경로는 원본 그대로 사용한다.
_orig_uuid_bind_processor = UUID.bind_processor
_orig_uuid_result_processor = UUID.result_processor


def _uuid_bind_processor(self, dialect):  # noqa: ANN001
    if dialect.name == "sqlite":
        def process(value):
            if value is None:
                return None
            if not isinstance(value, uuid.UUID):
                value = uuid.UUID(str(value))
            return value.hex
        return process
    return _orig_uuid_bind_processor(self, dialect)


def _uuid_result_processor(self, dialect, coltype):  # noqa: ANN001
    if dialect.name == "sqlite":
        def process(value):
            if value is None:
                return None
            return uuid.UUID(value) if self.as_uuid else value
        return process
    return _orig_uuid_result_processor(self, dialect, coltype)


UUID.bind_processor = _uuid_bind_processor
UUID.result_processor = _uuid_result_processor


from src.app.db.base import Base
from src.app.models.user import User, UserRole, UserStatus
from src.app.models.expert import Expert, DegreeType, OrgType, QualificationStatus
from src.app.core.security import get_password_hash, create_access_token
from src.main import app


# Test database URL (use in-memory SQLite for testing)
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture
async def engine():
    """Create test database engine."""
    # StaticPool로 단일 커넥션을 공유해야 in-memory SQLite를 시드 세션과 API 요청이 함께 본다.
    engine = create_async_engine(
        TEST_DATABASE_URL,
        echo=False,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    await engine.dispose()


@pytest.fixture
async def db_session(engine):
    """Create test database session."""
    async_session = async_sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    async with async_session() as session:
        yield session


@pytest.fixture
async def test_user(db_session: AsyncSession):
    """Create a test user."""
    user = User(
        email="test@example.com",
        password_hash=get_password_hash("testpass123"),
        name="Test User",
        role=UserRole.APPLICANT,
        status=UserStatus.ACTIVE,
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


@pytest.fixture
async def test_operator(db_session: AsyncSession):
    """Create a test operator user."""
    user = User(
        email="operator@example.com",
        password_hash=get_password_hash("operatorpass123"),
        name="Test Operator",
        role=UserRole.OPERATOR,
        status=UserStatus.ACTIVE,
    )
    db_session.add(user)
    await db_session.commit()
    await db_session.refresh(user)
    return user


@pytest.fixture
async def test_expert(db_session: AsyncSession, test_user: User):
    """Create a test expert."""
    expert = Expert(
        user_id=test_user.id,
        degree_type=DegreeType.PHD,
        degree_field="Computer Science",
        career_years=5,
        position="Professor",
        org_name="Test University",
        org_type=OrgType.UNIVERSITY,
        specialties=["ML", "DL"],
        certifications=[],
        qualification_status=QualificationStatus.PENDING,
    )
    db_session.add(expert)
    await db_session.commit()
    await db_session.refresh(expert)
    return expert


@pytest.fixture
def test_expert_id(test_expert: Expert) -> str:
    """Get test expert ID as string."""
    return str(test_expert.id)


# API Test Fixtures
@pytest.fixture
async def async_client(engine, db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """Create async HTTP client for API testing."""
    # get_db 의존성을 테스트 엔진으로 교체해 API 요청이 운영 PostgreSQL 대신 SQLite를 쓰게 한다.
    from src.app.db.session import get_db

    async def _override_get_db():
        async_session = async_sessionmaker(
            engine, class_=AsyncSession, expire_on_commit=False
        )
        async with async_session() as session:
            yield session

    app.dependency_overrides[get_db] = _override_get_db
    try:
        async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
        ) as client:
            yield client
    finally:
        app.dependency_overrides.pop(get_db, None)


@pytest.fixture
def user_token_headers(test_user: User) -> dict:
    """Create authorization headers for test user."""
    access_token = create_access_token(subject=str(test_user.id))
    return {"Authorization": f"Bearer {access_token}"}


@pytest.fixture
def operator_token_headers(test_operator: User) -> dict:
    """Create authorization headers for test operator."""
    access_token = create_access_token(subject=str(test_operator.id))
    return {"Authorization": f"Bearer {access_token}"}
