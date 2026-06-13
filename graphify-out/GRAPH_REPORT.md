# Graph Report - .  (2026-06-14)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1503 nodes · 3680 edges · 94 communities (76 shown, 18 thin omitted)
- Extraction: 61% EXTRACTED · 39% INFERRED · 0% AMBIGUOUS · INFERRED: 1447 edges (avg confidence: 0.51)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cb8b31c9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- [[_COMMUNITY_Answer Grading|Answer Grading]]
- [[_COMMUNITY_Expert Matching Logic|Expert Matching Logic]]
- [[_COMMUNITY_Application Management|Application Management]]
- [[_COMMUNITY_Question & Category Models|Question & Category Models]]
- [[_COMMUNITY_Matching Analytics|Matching Analytics]]
- [[_COMMUNITY_Auth Dependencies|Auth Dependencies]]
- [[_COMMUNITY_Report UI Pages|Report UI Pages]]
- [[_COMMUNITY_Company & Demand Management|Company & Demand Management]]
- [[_COMMUNITY_Admin Dashboard UI|Admin Dashboard UI]]
- [[_COMMUNITY_Frontend Dependencies|Frontend Dependencies]]
- [[_COMMUNITY_Evaluation API Logic|Evaluation API Logic]]
- [[_COMMUNITY_Matching UI Components|Matching UI Components]]
- [[_COMMUNITY_Report Data Models|Report Data Models]]
- [[_COMMUNITY_Password Reset UI|Password Reset UI]]
- [[_COMMUNITY_Matching Service API|Matching Service API]]
- [[_COMMUNITY_Expert Qualification Logic|Expert Qualification Logic]]
- [[_COMMUNITY_Question Service|Question Service]]
- [[_COMMUNITY_Auth & DB Base|Auth & DB Base]]
- [[_COMMUNITY_Company Models|Company Models]]
- [[_COMMUNITY_Application & Expert UI|Application & Expert UI]]
- [[_COMMUNITY_Question API Tests|Question API Tests]]
- [[_COMMUNITY_Question API Endpoints|Question API Endpoints]]
- [[_COMMUNITY_Matching Scoring Logic|Matching Scoring Logic]]
- [[_COMMUNITY_TypeScript Configuration|TypeScript Configuration]]
- [[_COMMUNITY_Evaluation API Tests|Evaluation API Tests]]
- [[_COMMUNITY_Question Service Tests|Question Service Tests]]
- [[_COMMUNITY_Answer Models|Answer Models]]
- [[_COMMUNITY_Admin & Company Models|Admin & Company Models]]
- [[_COMMUNITY_Grading Service Tests|Grading Service Tests]]
- [[_COMMUNITY_Auth State Management|Auth State Management]]
- [[_COMMUNITY_Kanban HTML Generator|Kanban HTML Generator]]
- [[_COMMUNITY_Expert Management API|Expert Management API]]
- [[_COMMUNITY_Report Generation API|Report Generation API]]
- [[_COMMUNITY_Authentication API|Authentication API]]
- [[_COMMUNITY_App Layouts|App Layouts]]
- [[_COMMUNITY_Semantic Similarity ML|Semantic Similarity ML]]
- [[_COMMUNITY_Expert Schemas|Expert Schemas]]
- [[_COMMUNITY_Redis Rate Limiter|Redis Rate Limiter]]
- [[_COMMUNITY_Activity Heatmap Generator|Activity Heatmap Generator]]
- [[_COMMUNITY_Database Session & Migrations|Database Session & Migrations]]
- [[_COMMUNITY_Question Management UI|Question Management UI]]
- [[_COMMUNITY_Login Rate Limiting|Login Rate Limiting]]
- [[_COMMUNITY_Deployment Log Analyzer|Deployment Log Analyzer]]
- [[_COMMUNITY_Grading Score Types|Grading Score Types]]
- [[_COMMUNITY_Database Tables|Database Tables]]
- [[_COMMUNITY_Devlog Parser|Devlog Parser]]
- [[_COMMUNITY_FastAPI App Entry|FastAPI App Entry]]
- [[_COMMUNITY_Productivity Time Analysis|Productivity Time Analysis]]
- [[_COMMUNITY_Security Utilities|Security Utilities]]
- [[_COMMUNITY_Application Settings|Application Settings]]
- [[_COMMUNITY_System Architecture Overview|System Architecture Overview]]
- [[_COMMUNITY_Commit Size Analyzer|Commit Size Analyzer]]
- [[_COMMUNITY_File History Analyzer|File History Analyzer]]
- [[_COMMUNITY_Backend Service Mapping|Backend Service Mapping]]
- [[_COMMUNITY_Core Domain Models|Core Domain Models]]
- [[_COMMUNITY_System Tech Stack|System Tech Stack]]
- [[_COMMUNITY_Root Layout Providers|Root Layout Providers]]
- [[_COMMUNITY_Workstation Manager UI|Workstation Manager UI]]
- [[_COMMUNITY_Report File Storage|Report File Storage]]
- [[_COMMUNITY_Expert Report Generator|Expert Report Generator]]
- [[_COMMUNITY_Email Notification Service|Email Notification Service]]
- [[_COMMUNITY_System Summary Generator|System Summary Generator]]
- [[_COMMUNITY_Infrastructure Components|Infrastructure Components]]
- [[_COMMUNITY_DB Migration Application|DB Migration Application]]
- [[_COMMUNITY_DB Migration Scores|DB Migration Scores]]
- [[_COMMUNITY_Stats HTML Generator|Stats HTML Generator]]
- [[_COMMUNITY_DB Migration Reports|DB Migration Reports]]
- [[_COMMUNITY_Project Documentation|Project Documentation]]
- [[_COMMUNITY_Jinja2 Template Env|Jinja2 Template Env]]
- [[_COMMUNITY_Matching Core Logic|Matching Core Logic]]
- [[_COMMUNITY_Password Hashing Utility|Password Hashing Utility]]
- [[_COMMUNITY_Matching Frontend Logic|Matching Frontend Logic]]
- [[_COMMUNITY_Next.js Config|Next.js Config]]
- [[_COMMUNITY_Tailwind Config|Tailwind Config]]
- [[_COMMUNITY_ML Module Init|ML Module Init]]
- [[_COMMUNITY_Expert Score Model|Expert Score Model]]
- [[_COMMUNITY_HTML Update Script|HTML Update Script]]
- [[_COMMUNITY_Grading Service Logic|Grading Service Logic]]
- [[_COMMUNITY_PDF Generation Service|PDF Generation Service]]
- [[_COMMUNITY_Grading & Scoring|Grading & Scoring]]
- [[_COMMUNITY_Report PDF Logic|Report PDF Logic]]
- [[_COMMUNITY_Project Changelog|Project Changelog]]
- [[_COMMUNITY_System Project Name|System Project Name]]
- [[_COMMUNITY_Password Reset Complete|Password Reset Complete]]
- [[_COMMUNITY_Password Reset Success|Password Reset Success]]
- [[_COMMUNITY_Report Types|Report Types]]
- [[_COMMUNITY_Score Types|Score Types]]
- [[_COMMUNITY_CAPTCHA Verification|CAPTCHA Verification]]

## God Nodes (most connected - your core abstractions)
1. `User` - 114 edges
2. `Expert` - 93 edges
3. `DemandStatus` - 75 edges
4. `QualificationStatus` - 73 edges
5. `MatchingStatus` - 67 edges
6. `QuestionType` - 62 edges
7. `Demand` - 60 edges
8. `Question` - 57 edges
9. `AnswerStatus` - 54 edges
10. `QuestionCategory` - 48 edges

## Surprising Connections (you probably didn't know these)
- `Dashboard UI` --conceptually_related_to--> `Next.js Frontend`  [INFERRED]
  .playwright-mcp/login-success-dashboard.png → backend/README.md
- `Login Success UI` --conceptually_related_to--> `Next.js Frontend`  [INFERRED]
  .playwright-mcp/login-success-after-reset.png → backend/README.md
- `LoginRequest` --uses--> `User`  [INFERRED]
  backend/src/app/api/v1/auth.py → backend/src/app/models/user.py
- `LoginResponse` --uses--> `User`  [INFERRED]
  backend/src/app/api/v1/auth.py → backend/src/app/models/user.py
- `UserCreate` --uses--> `User`  [INFERRED]
  backend/src/app/api/v1/auth.py → backend/src/app/models/user.py

## Import Cycles
- 1-file cycle: `backend/src/main.py -> backend/src/main.py`
- 1-file cycle: `backend/src/app/api/v1/applications.py -> backend/src/app/api/v1/applications.py`
- 1-file cycle: `backend/src/app/api/v1/companies.py -> backend/src/app/api/v1/companies.py`
- 1-file cycle: `backend/src/app/api/v1/evaluation.py -> backend/src/app/api/v1/evaluation.py`
- 1-file cycle: `backend/src/app/api/v1/experts.py -> backend/src/app/api/v1/experts.py`
- 1-file cycle: `backend/src/app/api/v1/matchings.py -> backend/src/app/api/v1/matchings.py`
- 1-file cycle: `backend/src/app/api/v1/questions.py -> backend/src/app/api/v1/questions.py`
- 1-file cycle: `backend/src/app/api/v1/reports.py -> backend/src/app/api/v1/reports.py`
- 1-file cycle: `backend/src/app/services/matching_service.py -> backend/src/app/services/matching_service.py`
- 1-file cycle: `scripts/generate-deployment.py -> scripts/generate-deployment.py`
- 1-file cycle: `scripts/generate-heatmap.py -> scripts/generate-heatmap.py`

## Communities (94 total, 18 thin omitted)

### Community 0 - "Answer Grading"
Cohesion: 0.12
Nodes (51): AIGradeRequest, AIGradeResponse, Answer, AnswerCreate, AnswerSubmitRequest, AnswerUpdate, AutoGradeRequest, AutoGradeResponse (+43 more)

### Community 1 - "Expert Matching Logic"
Cohesion: 0.13
Nodes (56): AutoMatchRequest, AutoMatchResponse, Demand, Expert, UUID, UUID, CompatibilityCheckResponse, Database base model and common imports. (+48 more)

### Community 2 - "Application Management"
Cohesion: 0.08
Nodes (52): Application, ApplicationCreate, ApplicationList, ApplicationReview, ApplicationStatus, ApplicationSummary, ApplicationUpdate, AsyncSession (+44 more)

### Community 3 - "Question & Category Models"
Cohesion: 0.11
Nodes (43): QuestionCategoryCreate, QuestionCategoryUpdate, QuestionCreate, QuestionType, QuestionUpdate, QuestionCategoryCreate, QuestionCategoryUpdate, QuestionCreate (+35 more)

### Community 4 - "Matching Analytics"
Cohesion: 0.06
Nodes (44): BaseModel, AutoMatchRequest, AutoMatchResponse, CompatibilityCheckResponse, MatchCandidate, Matching, MatchingAnalytics, MatchingBase (+36 more)

### Community 5 - "Auth Dependencies"
Cohesion: 0.09
Nodes (37): get_current_active_user(), get_current_admin(), get_current_evaluator(), get_current_operator(), get_current_user(), Get current operator user.      Args:         current_user: Current user      Re, Get current admin user.      Args:         current_user: Current user      Retur, Get current authenticated user.      Args:         token: JWT access token (+29 more)

### Community 6 - "Report UI Pages"
Cohesion: 0.08
Nodes (18): mockReportDetails, mockCompanies, mockConsultants, ReportPrintLayoutProps, mockReports, ConsultingReportContent, CreateReportRequest, EvaluationReportContent (+10 more)

### Community 7 - "Company & Demand Management"
Cohesion: 0.10
Nodes (38): AsyncSession, Demand, User, UUID, Company, CompanyCreate, CompanyList, CompanyUpdate (+30 more)

### Community 8 - "Admin Dashboard UI"
Cohesion: 0.09
Nodes (21): Consultant, mockConsultants, EvaluatorDashboard(), EvaluationPage(), GradingItem, mockGradingItems, HistoryPage(), ExpertPendingAnswers (+13 more)

### Community 9 - "Frontend Dependencies"
Cohesion: 0.05
Nodes (37): dependencies, axios, clsx, date-fns, @hookform/resolvers, html2canvas, jspdf, next (+29 more)

### Community 10 - "Evaluation API Logic"
Cohesion: 0.11
Nodes (36): AsyncSession, User, UUID, ExpertAnswersResponse, Expert answers summary response., ai_grade_answer(), auto_grade(), batch_auto_grade_expert_answers() (+28 more)

### Community 11 - "Matching UI Components"
Cohesion: 0.08
Nodes (27): MatchingPage(), matchingKeys, useMatching(), STATUS_LABELS, STATUS_VARIANTS, RecommendationCard(), RecommendationCardProps, AutoMatchRequest (+19 more)

### Community 12 - "Report Data Models"
Cohesion: 0.10
Nodes (35): Report model for generated reports and PDF exports., Types of reports that can be generated., Report generation status., ReportStatus, ReportType, ExpertReportAnswerDetail, ExpertReportCategoryScore, ExpertReportData (+27 more)

### Community 13 - "Password Reset UI"
Cohesion: 0.07
Nodes (17): ForgotPasswordForm, REPORT_OPTIONS, ReportType, ResetPasswordForm, AlertProps, Button, ButtonProps, Card (+9 more)

### Community 14 - "Matching Service API"
Cohesion: 0.14
Nodes (32): AsyncSession, User, UUID, Matching, auto_match(), calculate_match_score(), check_compatibility(), create_auto_matchings() (+24 more)

### Community 15 - "Expert Qualification Logic"
Cohesion: 0.09
Nodes (21): DegreeType, OrgType, Organization type enum., OrgType, QualificationCheck, QualificationStatus, Tests for qualification verification logic., Test unrelated field even with sufficient career - should be DISQUALIFIED. (+13 more)

### Community 16 - "Question Service"
Cohesion: 0.13
Nodes (19): Any, AsyncSession, Specialty, Question, QuestionCategory, QuestionService, Question service layer for business logic., Service for question and category management. (+11 more)

### Community 17 - "Auth & DB Base"
Cohesion: 0.09
Nodes (28): AsyncClient, AsyncSession, Expert, User, create_access_token(), get_password_hash(), Create JWT access token.      Args:         subject: Token subject (usually user, Hash password.      Args:         password: Plain text password      Returns: (+20 more)

### Community 18 - "Company Models"
Cohesion: 0.14
Nodes (30): CompanySize, IndustryType, Company, CompanyBase, CompanyCreate, CompanyInDB, CompanyList, CompanyUpdate (+22 more)

### Community 19 - "Application & Expert UI"
Cohesion: 0.13
Nodes (19): ApplicationPage(), ApplicantDashboard(), useApplication(), useExpert(), Application, ApplicationDraft, ApplicationStatus, Document (+11 more)

### Community 20 - "Question API Tests"
Cohesion: 0.10
Nodes (29): AsyncClient, Integration tests for Questions API., Test creating a question category via API., Test creating a question via API., Test listing questions via API., Test listing questions with filters via API., Test getting a specific question via API., Test updating a question via API. (+21 more)

### Community 21 - "Question API Endpoints"
Cohesion: 0.13
Nodes (27): AsyncSession, Specialty, User, UUID, create_category(), create_question(), delete_category(), delete_question() (+19 more)

### Community 22 - "Matching Scoring Logic"
Cohesion: 0.14
Nodes (17): Any, AsyncSession, Demand, Expert, MatchingService, Matching Service for intelligent expert-demand matching., Calculate specialty match score.          Returns 100 if all required specialtie, Calculate qualification status score.          QUALIFIED: 100, PENDING: 60, DISQ (+9 more)

### Community 23 - "TypeScript Configuration"
Cohesion: 0.08
Nodes (25): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+17 more)

### Community 24 - "Evaluation API Tests"
Cohesion: 0.12
Nodes (23): AsyncClient, Integration tests for Evaluation API., Test getting an answer via API., Test creating an answer via API., Test updating a draft answer via API., Test auto-grading with correct answer via API., Test manual grading via API., Test getting all answers for an expert via API. (+15 more)

### Community 25 - "Question Service Tests"
Cohesion: 0.08
Nodes (23): Unit tests for Question Service., Test creating a question., Test getting a question by ID., Test creating a question category., Test listing questions with filters., Test updating a question., Test soft deleting a question., Test getting questions filtered by specialties. (+15 more)

### Community 26 - "Answer Models"
Cohesion: 0.10
Nodes (22): Answer, AnswerBase, AnswerCreate, AnswerInDB, AnswerSubmitRequest, AnswerSubmitResponse, AnswerUpdate, AutoGradeRequest (+14 more)

### Community 27 - "Admin & Company Models"
Cohesion: 0.15
Nodes (18): AsyncSession, User, Application, Application model for expert applications.      Represents an application submit, Company, Company (Demand) model for companies seeking expert matching., Company model representing demand companies.      Companies that request expert, DashboardResponse (+10 more)

### Community 28 - "Grading Service Tests"
Cohesion: 0.18
Nodes (21): AsyncSession, Expert, Unit tests for Grading Service., Test auto-grading a single choice question with correct answer., Test that auto-grading fails for subjective questions., Test manual grading of a subjective question., Test that manual grading validates score against max_score., Test submitting a new answer. (+13 more)

### Community 29 - "Auth State Management"
Cohesion: 0.16
Nodes (13): useAuthApi(), LoginContent(), RegisterPage(), AuthState, useAuthStore, ExpertState, useExpertStore, LoginRequest (+5 more)

### Community 30 - "Kanban HTML Generator"
Cohesion: 0.15
Nodes (20): format_date(), generate_card_html(), generate_column_html(), generate_html(), get_type_info(), main(), Generate HTML for a kanban column, Generate complete HTML page (+12 more)

### Community 31 - "Expert Management API"
Cohesion: 0.17
Nodes (19): AsyncSession, Expert, User, UUID, ExpertCreate, ExpertUpdate, QualificationVerifyRequest, QualificationVerifyResponse (+11 more)

### Community 32 - "Report Generation API"
Cohesion: 0.20
Nodes (19): AsyncSession, User, download_report(), generate_report(), generate_summary_pdf_report(), get_evaluations_report(), get_experts_report(), get_matchings_report() (+11 more)

### Community 33 - "Authentication API"
Cohesion: 0.11
Nodes (22): AsyncSession, Request, User, LoginRequest, LoginResponse, PasswordResetRequest, PasswordResetResponse, PasswordResetVerify (+14 more)

### Community 34 - "App Layouts"
Cohesion: 0.15
Nodes (9): AdminLayout(), ApplicantLayout(), AdminDashboard(), EvaluatorLayout(), useAuth(), HeaderProps, menuItems, SidebarItem (+1 more)

### Community 35 - "Semantic Similarity ML"
Cohesion: 0.16
Nodes (10): Semantic similarity module using sentence transformers.  This module provides te, Fallback keyword-based similarity when model is unavailable.          Uses Jacca, Find the most similar candidates to a query.          Args:             query: Q, Semantic text matcher using sentence-transformers.      Uses a multilingual mode, Compute comprehensive profile match score.          Combines bio-to-description, Check if the semantic model is available.          Returns:             True if, Lazy load the sentence transformer model., Compute semantic similarity between two texts.          Args:             text1: (+2 more)

### Community 36 - "Expert Schemas"
Cohesion: 0.20
Nodes (17): DegreeType, Config, Expert, ExpertBase, ExpertCreate, ExpertInDB, ExpertUpdate, QualificationCheck (+9 more)

### Community 37 - "Redis Rate Limiter"
Cohesion: 0.18
Nodes (10): RateLimiter, Record an attempt and check if limit is exceeded.          Args:             ide, Reset rate limit for an identifier.          Args:             identifier: Uniqu, Rate limiter using Redis for tracking request counts., Initialize rate limiter.          Args:             redis_url: Redis connection, Get Redis connection., Generate Redis key for rate limiting.          Args:             identifier: Uni, Generate Redis key for blocked status.          Args:             identifier: Un (+2 more)

### Community 38 - "Activity Heatmap Generator"
Cohesion: 0.20
Nodes (16): calculate_streak(), count_commits_by_date(), generate_heatmap_grid(), generate_html(), generate_legend_html(), get_date_only(), get_date_range(), main() (+8 more)

### Community 39 - "Database Session & Migrations"
Cohesion: 0.13
Nodes (13): Alembic environment configuration., Run migrations in 'offline' mode.      This configures the context with just a U, Run migrations in 'online' mode.      In this scenario we need to create an Engi, run_migrations_offline(), run_migrations_online(), AsyncSession, get_db(), Database session management. (+5 more)

### Community 40 - "Question Management UI"
Cohesion: 0.17
Nodes (13): DIFFICULTY_OPTIONS, FormData, QUESTION_TYPES, SPECIALTY_OPTIONS, Difficulty, EvaluationSession, EvaluationStatus, Question (+5 more)

### Community 41 - "Login Rate Limiting"
Cohesion: 0.38
Nodes (6): Request, check_login_rate_limit(), get_client_ip(), Rate limiting utilities using Redis., Get client IP address from request.      Args:         request: FastAPI request, Check login rate limit for the request.      Args:         request: FastAPI requ

### Community 42 - "Deployment Log Analyzer"
Cohesion: 0.23
Nodes (13): analyze_deployment_frequency(), categorize_deployment(), format_date(), generate_html(), get_deployment_logs(), main(), parse_date(), datetime (+5 more)

### Community 43 - "Grading Score Types"
Cohesion: 0.18
Nodes (11): AIGradeRequest, AIGradeResponse, BatchGradeRequest, BatchGradeResponse, CategoryScoreSummary, CategoryStats, ExpertScoreBase, ExpertScoreResponse (+3 more)

### Community 44 - "Database Tables"
Cohesion: 0.22
Nodes (11): answers, applications, companies, demands, expert_scores, experts, matchings, question_categories (+3 more)

### Community 45 - "Devlog Parser"
Cohesion: 0.29
Nodes (10): analyze_file_categories(), generate_statistics(), main(), parse_all_devlogs(), parse_devlog_file(), Path, Parse all dev-log files in directory, Analyze file changes by category (frontend/backend/docs/etc) (+2 more)

### Community 46 - "FastAPI App Entry"
Cohesion: 0.22
Nodes (7): FastAPI, health_check(), lifespan(), FastAPI application entry point., Manage application lifespan., Health check endpoint., API v1 router that combines all API routers.

### Community 47 - "Productivity Time Analysis"
Cohesion: 0.29
Nodes (9): analyze_by_hour(), analyze_by_weekday(), find_most_productive_time(), generate_html(), main(), Analyze commits by hour of day, Analyze commits by day of week, Find most productive time period (+1 more)

### Community 48 - "Security Utilities"
Cohesion: 0.25
Nodes (8): Any, create_refresh_token(), Security utilities for authentication and authorization., Create JWT refresh token.      Args:         subject: Token subject (usually use, Verify JWT token.      Args:         token: JWT token to verify      Returns:, Verify plain password against hashed password.      Args:         plain_password, verify_password(), verify_token()

### Community 49 - "Application Settings"
Cohesion: 0.22
Nodes (6): BaseSettings, Application settings., Parse CORS origins from string or list., Check if running in development mode., Check if running in production mode., Settings

### Community 50 - "System Architecture Overview"
Cohesion: 0.29
Nodes (8): FastAPI Backend, PostgreSQL (Supabase), Redis, Next.js Frontend, PDF Generation Utility, Dashboard UI, Login Success UI, AX 코칭단 평가 시스템

### Community 51 - "Commit Size Analyzer"
Cohesion: 0.36
Nodes (7): analyze_commit_sizes(), categorize_commit_size(), generate_html(), main(), Categorize commit by size, Analyze commit size distribution, Generate commit size analysis HTML page

### Community 52 - "File History Analyzer"
Cohesion: 0.36
Nodes (7): analyze_file_changes(), categorize_files(), generate_html(), main(), Analyze file changes across all commits, Categorize files by type, Generate files history HTML page

### Community 53 - "Backend Service Mapping"
Cohesion: 0.33
Nodes (7): Evaluation API, Questions API, Answer Model, Question Model, QuestionCategory Model, Grading Service, Question Service

### Community 54 - "Core Domain Models"
Cohesion: 0.29
Nodes (7): Answer Model, Application Model, Company Model, Expert Model, Matching Model, Question Model, User Model

### Community 55 - "System Tech Stack"
Cohesion: 0.29
Nodes (7): FastAPI Backend, Next.js Frontend, GradingService, PostgreSQL 15, QuestionService, Redis 7, AX 코칭단 전문가 평가 및 매칭 시스템

### Community 56 - "Root Layout Providers"
Cohesion: 0.40
Nodes (3): inter, metadata, Providers()

### Community 57 - "Workstation Manager UI"
Cohesion: 0.47
Nodes (6): PamOut Workstation Manager, Activity Heatmap Page, Kanban Board Page, Development Statistics Page, Time Analysis Page, Development Timeline Page

### Community 58 - "Report File Storage"
Cohesion: 0.40
Nodes (3): Path, Ensure reports directory exists., Save report content to file and return the file path.          Args:

### Community 59 - "Expert Report Generator"
Cohesion: 0.50
Nodes (3): ExpertReportData, Generate HTML for expert evaluation report., Generate PDF for an expert evaluation report.          Args:             data: E

### Community 61 - "Email Notification Service"
Cohesion: 0.50
Nodes (3): EmailService, Email service for sending notifications., Send password reset email.          Args:             email: Recipient email add

### Community 62 - "System Summary Generator"
Cohesion: 0.50
Nodes (3): Generate HTML for system summary report., Generate PDF for a system summary report.          Args:             data: Syste, SystemReportData

### Community 63 - "Infrastructure Components"
Cohesion: 0.40
Nodes (5): Backend (FastAPI), Database (PostgreSQL), Frontend (Next.js 14), ML Service (Sentence-Transformers), Redis Cache

### Community 64 - "DB Migration Application"
Cohesion: 0.40
Nodes (4): downgrade(), Downgrade database - Remove Application, Company, Demand, and Matching tables., Upgrade database - Add new tables for Application, Company, Demand, and Matching, upgrade()

### Community 65 - "DB Migration Scores"
Cohesion: 0.40
Nodes (4): downgrade(), Create expert_scores table for caching aggregated expert evaluation scores., Drop expert_scores table., upgrade()

### Community 66 - "Stats HTML Generator"
Cohesion: 0.67
Nodes (3): generate_stats_html(), main(), Generate statistics HTML page

### Community 68 - "Project Documentation"
Cohesion: 1.00
Nodes (3): AX Coaching Evaluation System, Development Plan, Product Requirements Document

### Community 70 - "Matching Core Logic"
Cohesion: 0.67
Nodes (3): AX 코칭단 평가 시스템, matching_service.py, similarity.py

### Community 72 - "Matching Frontend Logic"
Cohesion: 0.67
Nodes (3): matchings.ts, RecommendationCard.tsx, useMatching.ts

### Community 93 - "CAPTCHA Verification"
Cohesion: 0.50
Nodes (3): CAPTCHA verification utilities using Google reCAPTCHA v3., Verify reCAPTCHA v3 token.      Args:         token: reCAPTCHA token from fronte, verify_recaptcha()

## Knowledge Gaps
- **168 isolated node(s):** `Redis`, `AsyncSession`, `Environment`, `Path`, `Config` (+163 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `Expert Matching Logic` to `Answer Grading`, `Authentication API`, `Application Management`, `Question & Category Models`, `Report Generation API`, `Auth Dependencies`, `Company & Demand Management`, `Evaluation API Logic`, `Matching Service API`, `Expert Qualification Logic`, `Auth & DB Base`, `Question API Endpoints`, `Matching Scoring Logic`, `Admin & Company Models`, `Expert Management API`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Why does `Expert` connect `Expert Matching Logic` to `Answer Grading`, `Report Generation API`, `Application Management`, `Evaluation API Logic`, `Matching Service API`, `Expert Qualification Logic`, `Auth & DB Base`, `Matching Scoring Logic`, `Admin & Company Models`, `Grading Service Tests`, `Expert Management API`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Why does `FastAPI` connect `FastAPI App Entry` to `Report Generation API`, `Authentication API`, `Application Management`, `Auth Dependencies`, `Company & Demand Management`, `Login Rate Limiting`, `Evaluation API Logic`, `Matching Service API`, `Auth & DB Base`, `Question API Endpoints`, `Admin & Company Models`, `CAPTCHA Verification`, `Expert Management API`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 112 inferred relationships involving `User` (e.g. with `AIGradeRequest` and `AnswerCreate`) actually correct?**
  _`User` has 112 INFERRED edges - model-reasoned connections that need verification._
- **Are the 91 inferred relationships involving `Expert` (e.g. with `AIGradeRequest` and `AIGradeResponse`) actually correct?**
  _`Expert` has 91 INFERRED edges - model-reasoned connections that need verification._
- **Are the 72 inferred relationships involving `DemandStatus` (e.g. with `AutoMatchRequest` and `AutoMatchResponse`) actually correct?**
  _`DemandStatus` has 72 INFERRED edges - model-reasoned connections that need verification._
- **Are the 70 inferred relationships involving `QualificationStatus` (e.g. with `AutoMatchRequest` and `AutoMatchResponse`) actually correct?**
  _`QualificationStatus` has 70 INFERRED edges - model-reasoned connections that need verification._