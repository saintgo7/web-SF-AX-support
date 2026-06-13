<!-- 프로젝트 현재 상태와 잔여 작업, 테스트 증거를 정리한 스윕 보고서 -->
# STATUS — SmartFactory AX Support (AX 코칭단 관리 시스템)

> 자동 포트폴리오 스윕(2026-06-14) 작성. 모든 변경은 `claude/sweep-2026-06-13` 브랜치에서만 수행했고, 운영 코드는 건드리지 않았다.

## 목적
스마트공장 AX 코칭단 전문가(약 100명)를 선정·평가하고, 수요기업(약 200개)과 매칭하기 위한 풀스택 평가·관리 플랫폼이다. 주요 기능은 전문가 자격요건 자동 검증(A), AX 기능별 질의응답·채점(B), 평가 점수 산정·보고서 PDF 출력(C), 수요기업 매칭 지원(D)이다.

## 기술 스택 (검증됨)
- **Backend**: FastAPI + SQLAlchemy 2.0(async) + asyncpg(PostgreSQL) + Alembic + Poetry. Python 3.11. ML 의존성(scikit-learn, sentence-transformers) 포함. 소스 56개(.py).
- **Frontend**: Next.js 14.1.0(App Router) + TypeScript + TailwindCSS + Zustand + React Query + React Hook Form. 소스 약 82개(.tsx 41, .ts 41).
- **API 라우터**(검증됨): `auth`, `experts`, `applications`, `questions`, `evaluation`, `companies`, `matchings`, `reports`, `admin`.
- **프론트 라우트**(검증됨): `/auth/*`, `/applicant/*`, `/evaluator/*`, `/admin/*` 4개 역할 영역.

## 현재 상태 — 동작하는 것 vs 안 되는 것

### Backend 테스트 (실측, `python3 -m pytest` 기준)
- **스윕 진입 전**: 10 passed / 3 failed / **43 errors** (전부 SQLite가 PostgreSQL 전용 `UUID` 타입을 컴파일하지 못해 `Base.metadata.create_all` 자체가 실패).
- **스윕 종료 후**: **32 passed / 24 failed / 0 errors** (동일 명령으로 재현 확인).
- 통과 영역: `test_qualification.py`(자격검증 순수 로직 10건), `test_grading_service.py`, `test_evaluation_api.py` 일부, `test_question_service.py` 대부분, `test_questions_api.py` 일부.
- 남은 24건 실패의 원인 분류(실측).
  - 약 22건: 모델이 `sqlalchemy.dialects.postgresql.UUID`/`JSONB`를 직접 사용한다. DDL 렌더링은 스윕에서 우회했으나, **bind/result 값 변환**(`UUID.process` 가 `value.hex` 호출)은 우회되지 않아 JWT `sub`로 들어온 문자열 id 바인딩 시 `'str' object has no attribute 'hex'` 발생.
  - 1건: `QuestionUpdate` 스키마가 `QuestionBase`를 상속해 `category_id`, `q_type`가 필수다. 테스트는 부분 업데이트를 기대하나 스키마가 허용하지 않아 `ValidationError`.
  - 나머지: 위 UUID 바인딩 오류의 변형.

### Frontend 빌드/타입체크
- `frontend/node_modules` **부재**. 스윕 시간예산(약 120초) 안에서 `npm install`(무거운 설치)은 건너뛰었다. 따라서 `tsc --noEmit`, `next build`, `next lint`는 **이번 스윕에서 실행하지 못했다(미검증)**.
- 프론트 테스트 러너(jest 등)는 없음. 의미 있는 검증은 타입체크·빌드뿐이다.

## 이번 스윕에서 한 것 (모두 테스트 전용·가역적)
1. `backend/tests/conftest.py` — SQLite 다이얼렉트용 `@compiles(UUID/JSONB, "sqlite")` 등록(DDL 렌더링 우회). **운영 모델 정의는 미변경.**
2. `backend/tests/conftest.py` — 테스트 엔진을 `StaticPool` + 단일 커넥션으로 변경해 in-memory SQLite를 시드 세션과 API 요청이 공유하도록 함.
3. `backend/tests/conftest.py` — `async_client` 픽스처에서 `app.dependency_overrides[get_db]`로 API 요청이 운영 PostgreSQL 대신 테스트 엔진을 쓰게 함(이로써 `asyncpg` 실연결 오류 제거).
4. `backend/tests/conftest.py` — `create_access_token(data={...})` → `create_access_token(subject=...)`로 실제 시그니처에 맞춤(`TypeError` 제거).
5. `backend/tests/test_question_service.py` — 누락된 `QuestionCategoryUpdate` import 추가(`NameError` 제거, 해당 테스트 통과 확인).

선반영(pre-existing) WIP도 이 체크포인트에 포함: `frontend/src/app/auth/login/page.tsx`, `frontend/src/app/auth/reset-password/page.tsx`의 `useSearchParams()` Suspense 바운더리 래핑. 이는 DEV_LOG의 "알려진 이슈"에 적힌 Next.js 빌드 경고를 의도대로 해소하는 변경으로 보인다(node_modules 부재로 빌드 미검증).

## 끝내기 위한 구체적 잔여 단계
1. **(운영 코드 변경, 위험)** 크로스-다이얼렉트 UUID 타입 도입. `src/app/db/base.py`의 `UUIDMixin`과 각 모델의 `UUID(as_uuid=True)`/`JSONB` 컬럼을 `TypeDecorator` 기반 GUID/JSON 타입으로 교체(전형적인 SQLAlchemy GUID 레시피). 이러면 테스트 SQLite와 운영 PostgreSQL 양쪽에서 bind/result 변환이 성립한다. 다중 파일·DB 계층 변경이라 스윕 범위 밖. 대안: 테스트를 실제 PostgreSQL(예: testcontainers / docker-compose의 PG)에서 돌린다.
2. **(스키마/계약 변경)** `QuestionUpdate`를 부분 업데이트 허용(전 필드 Optional)으로 바꾸거나, 테스트를 전체 필드 제공으로 수정. API 계약에 영향이 있으니 의도 확인 후 진행.
3. **(프론트)** `npm install` 후 `npm run type-check`, `npm run build`, `npm run lint` 실행해 빌드 가능 여부와 Suspense 수정의 정합성을 검증.
4. **(기능)** DEV_LOG "다음 개발 예정": 보고서 API 연동(Mock→실 API), 관리자 대시보드 확장.
5. **(품질)** Pydantic V2 class-based `Config` deprecation 경고 다수 — `ConfigDict`로 마이그레이션 권장(긴급도 낮음).

## 위험·주의 (미검증 항목 명시)
- `firebase-debug.log`가 리포지토리 루트에 있다. CLAUDE.md는 Supabase를 명시하나 README는 Redis/PostgreSQL을 명시 — 인프라 구성이 문서 간 불일치(미검증, 운영 환경 확인 필요).
- 프론트 빌드·타입체크는 **이번 스윕 미검증**. "동작" 주장은 backend pytest 결과에 한정한다.
- 운영 DB 연결 문자열·시크릿은 커밋하지 않았다(`.env*` 등 제외 확인).

---

## English Summary
Full-stack platform (FastAPI + Next.js 14) for evaluating/matching ~100 AX coaching experts with ~200 demand companies.

**Test evidence (verified):** Backend pytest went from **10 passed / 3 failed / 43 errors** (entry) to **32 passed / 24 failed / 0 errors** (exit) via test-only, reversible fixes in `conftest.py` and one test import. All errors (SQLite failing to compile PostgreSQL `UUID` types during table creation) are resolved.

**Why the remaining 24 fail:** ~22 are the deeper design gap — models bind UUID values via the Postgres-only type whose processor expects a UUID object but receives the JWT-string id (`'str' has no attribute 'hex'`). Fixing this properly needs a cross-dialect `TypeDecorator`/GUID type in production models (multi-file DB-layer change) or running tests against real PostgreSQL — both out of scope for a safe sweep. 1 failure is a `QuestionUpdate` schema requiring fields a partial-update test omits (schema/contract change, out of scope).

**Frontend:** `node_modules` absent; `tsc`/`next build`/`lint` were NOT run this sweep (time-boxed; heavy install skipped). The pre-existing WIP wraps `useSearchParams()` pages in `Suspense` — the textbook fix for the build warning noted in DEV_LOG — but is unverified without a build.

**Pre-existing WIP** (Suspense fixes on login/reset-password) is included in this checkpoint commit.

---

## 책/논문(기술 보고서) 작성 가능성 — 개요
이 프로젝트는 풍부한 기획 문서(`docs/planning/01_PRD.md`~`07_CODING_CONVENTION.md`, `docs/DEVELOPMENT_PROGRESS.md`, `docs/CHANGELOG.md`)와 실동작 코드를 갖춰, 코드가 미완이어도 **사례 연구형 기술 보고서**를 쓸 만하다. 단 정량 평가(매칭 정확도·채점 신뢰도 등)는 미실측이므로 §11(논문 정직성)에 따라 실측 전에는 추정·예시로 명시해야 한다.

제안 목차와 기존 자료 매핑.
1. **서론·문제정의** — AX 코칭단 선정/매칭의 규모와 난점. 자료: README, `docs/planning/01_PRD.md`.
2. **요구사항·기능 명세** — 기능 A~D. 자료: `01_PRD.md`, `03_USER_FLOW.md`.
3. **시스템 아키텍처** — FastAPI/Next.js 분리, 역할 기반 4개 영역, API 라우터 9종. 자료: README 구조도, `02_TRD.md`, 실제 `src/app/api/v1/*`.
4. **데이터 모델 설계** — 전문가·기업·문항·답변·매칭·보고서 엔터티. 자료: `04_DATABASE_DESIGN.md`, `src/app/models/*`.
5. **자격요건 자동검증 로직** — 학위/경력/분야 매칭 판정. 자료: `test_qualification.py`(통과), 자격검증 서비스 코드. **실측 가능한 유일한 검증된 알고리즘 영역.**
6. **평가·채점 시스템** — 문항 DB, 자동/수동 채점. 자료: `question_service`, `grading_service`, 관련 테스트.
7. **매칭 알고리즘** — 전문가-기업 적합도. 자료: `matchings.py`, sentence-transformers 의존성(구현 깊이 미검증, 확인 필요).
8. **품질·테스트 전략** — pytest 구성, 크로스-다이얼렉트 테스트 함정(본 STATUS의 UUID/JSONB 사례가 좋은 lessons-learned 소재). 자료: 본 보고서 + `conftest.py`.
9. **한계·향후 과제** — 위 "잔여 단계", 인프라 문서 불일치, 정량평가 부재.

**Book/paper potential: low** — 연구 신규성보다 엔지니어링 사례 성격이 강하고, 정량 결과가 아직 없다. 사내 기술 보고서/개발 사례집 수준에는 충분하다.
