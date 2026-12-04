# InvestGuide Project State

## Project summary

InvestGuide is an AI-powered Zimbabwean investment intelligence and education platform focused on ZSE, VFEX, REITs, Zimbabwean macroeconomic context, company fundamentals, financial news, and evidence-based decision support.

- Version: `0.1.0-alpha`
- Repository: `tymcruxxer/INVESTGUIDE`
- Architecture: modular monorepo / modular monolith
- Last completed sprint: Sprint 056 — Connector Registry & Connector Framework
- Active sprint: Sprint 057 — Technical Consolidation

## Current sprint

**Sprint 057 objective:** reconcile current-state documentation, repair and test API route registration, add GitHub Actions validation, and reject unsafe development defaults at production startup.

**Branch:** `sprint/057-technical-consolidation`

### Sprint 057 checklist

- [x] Inspect `AGENT.md`, root/backend/frontend READMEs, PRD, project state, context history, and connector/ingestion architecture documents.
- [x] Confirm Sprint 056 is the latest recorded completed sprint.
- [x] Identify malformed literal newline markers in `backend/app/api/v1/router.py`.
- [ ] Repair router and add route-registration regression test.
- [ ] Add production runtime configuration validation and tests.
- [ ] Add GitHub Actions backend/frontend CI.
- [ ] Reconcile current-state documentation and append Sprint 057 history.
- [ ] Review CI results and close sprint only when acceptance criteria pass.

## Current implementation status

| Area | Current state |
|---|---|
| Frontend | Next.js 14.2 / React 18 foundation with authentication, onboarding, dashboard, assets, company research, financial/dividend panels, news, macro, sector/industry, comparisons, education, settings and administration screens. |
| Backend | FastAPI modular API with auth/profile, assets, companies, news, financial and dividend intelligence, macro, sectors/industries, research, ingestion, and admin APIs. |
| Database | PostgreSQL 16, SQLAlchemy 2, Alembic migrations and development seed workflows. Local runtime validation was documented in earlier sprints; it has not been rerun as part of this sprint yet. |
| Market data | Asset/company data models and ingestion contracts exist. A verified, continuously refreshed broad ZSE/VFEX market-data feed is not established. |
| Financial intelligence | Deterministic financial-statement and dividend calculations exist. Coverage and confidence depend on available, correctly sourced records. |
| Analytics | Central analytics contracts/registry and deterministic research engines exist. Not every planned score category has production-grade calculations. |
| News/macro | News classification and macro/sector research foundations exist. Full continuously refreshed, source-verified aggregation and quantitative historical sensitivity remain incomplete. |
| Data operations | Data Source Registry, Connector Registry and Ingestion Operations Centre provide administrative control-plane functionality. Connector execution, parsers, workers, queues and scheduling are not yet implemented. |
| AI | Deterministic research and explanation foundations exist. LLM chat, embeddings, RAG and grounded conversational research are not yet implemented. |
| Personal finance | Investor onboarding/profile foundations exist. Full watchlists, portfolio holdings, transaction tracking, goals and portfolio analytics remain incomplete. |
| Administration | Admin shell, user/role management, source registry, ingestion operations and connector registry UI/API foundations exist. |
| Testing | Backend pytest suite and frontend lint/type-check/build have been recorded as passing in Sprint 056. These results are historical until CI reruns them on this branch. |
| Deployment | Production deployment and operational monitoring are not yet established. |

## Technology baseline

- Frontend: Next.js 14.2.x, React 18.3.x, TypeScript 5.3.x, TailwindCSS 3.4.x, Zustand, TanStack Query.
- Backend: Python 3.12+ target, FastAPI, Pydantic v2, SQLAlchemy 2.x, Alembic, PostgreSQL.
- Development: Docker Compose, pytest, npm, GitHub.
- AI/analytics: deterministic analytics and research foundations; LLM/RAG integration deferred.

Protected architecture decisions are recorded in `AGENT.md`. Do not upgrade major frameworks, replace the modular monorepo, or introduce a broker/trading execution feature without explicit approval.

## Active blockers and limitations

- The API router source requires the Sprint 057 repair and regression check.
- Dedicated CI was not present at Sprint 056; Sprint 057 introduces it.
- Production startup configuration needs fail-fast validation; this is not a replacement for full authentication, session, secret-management, and deployment hardening.
- Connector metadata does not execute live integrations.
- Secure secret-manager integration, parser registry, background workers, queues, schedulers and runtime connector health checks remain unimplemented.
- Broad verified market-data coverage and automated freshness remain unimplemented.
- LLM/RAG, portfolio management, watchlists, goals, notifications and production deployment remain future work.

## Next immediate task

Complete Sprint 057 validation, review the GitHub Actions run, and close the sprint before starting Sprint 058. Sprint 058 should design and implement the executable connector/parser boundary without enabling uncontrolled live ingestion.

## Last updated

- Sprint: 057
- Date: 2026-12-04
- Update: repository inspection and Sprint 057 implementation branch started.
