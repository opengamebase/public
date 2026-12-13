# This Makefile targets the engineering mother copy: the local stack, the reference
# implementation and its tests are not part of this published repository. Only the
# contract-layer checks run here — see .github/workflows/contract-ci.yml.
SHELL := /bin/bash
# Local loopback stack. Secrets stay in gitignored env files; ports are bound
# only to 127.0.0.1 by deploy/docker-compose.local.yml. Do not use this
# override on a VPS or public host. Do not start nginx from here (it publishes
# 8080 on all interfaces).
COMPOSE := docker compose --env-file deploy/.env --env-file .env -p opengamebase-v7 \
	-f deploy/docker-compose.yml -f deploy/docker-compose.local.yml

.PHONY: bootstrap dev down test test-unit test-integration test-e2e lint fmt \
        migrate revision check-codes check-skill seed upstream-check sbom check \
        stack-local stack-local-stop check-local

bootstrap: ## 起依赖 → 迁移 → 配索引 → 灌种子
	$(COMPOSE) up -d postgres redis meili minio
	sleep 8
	$(MAKE) migrate
	python scripts/init_meili.py
	python scripts/seed_data.py
	@echo "bootstrap done"

stack-local: ## 仅回环依赖（postgres/redis/meili/minio），不启动 api/web/nginx
	$(COMPOSE) up -d postgres redis meili minio

stack-local-stop: ## 停止回环依赖，不删卷
	$(COMPOSE) stop postgres redis meili minio

dev: ## 起全栈（会启动 nginx:8080，可能与本机其它服务冲突）
	$(COMPOSE) up -d --build

down:
	$(COMPOSE) down -v

migrate: ## 执行迁移
	cd apps/api && alembic upgrade head

revision: ## 生成迁移：make revision m="add x"
	cd apps/api && alembic revision --autogenerate -m "$(m)"

test: test-unit test-integration check-codes

test-unit:
	pytest tests/unit -q --timeout=300

test-integration:
	$(MAKE) stack-local
	python scripts/run_local_integration.py

test-e2e:
	pytest tests/e2e -q --timeout=180

lint:
	ruff check . && mypy apps/api/app packages/shared_schemas
	cd apps/web && npm run lint && npx tsc --noEmit

fmt:
	ruff format . && cd apps/web && npm run lint -- --fix

check-codes: ## 错误码/枚举唯一性门禁（规格书 29 章、6.2）
	python scripts/check_error_codes.py
	python scripts/check_enums.py

check-skill: ## 校验 SKILL.md（调用现有 validate_skill_md，不虚构 lint 子命令）
	python scripts/lint_skill_md.py "$(path)"

seed:
	python scripts/seed_data.py

upstream-check:
	python scripts/check_upstream_repos.py
	python scripts/check_mirror_blocklist.py

sbom: ## 依赖清单与许可证扫描
	syft dir:. -o cyclonedx-json=build/sbom.json
	cd apps/web && npm audit --audit-level=high

# AGENTS.md 全套离线门禁 + pytest。alignment 必须带 --strict。
# 不包含 tests/integration：那需要本机回环栈，见 check-local。
check:
	python tools/verify_spec.py
	python tools/verify_imports.py
	python scripts/check_error_codes.py
	python scripts/check_enums.py
	python scripts/check_upstream_repos.py
	python tools/check_alignment.py --strict
	python scripts/build_site.py --check
	python scripts/check_site_ui.py
	python scripts/check_public_web.py
	python scripts/check_codegen_guard.py
	python scripts/check_brand_guard.py
	python scripts/check_lockfiles.py
	python scripts/check_legal_guard.py
	python scripts/check_docs_i18n.py
	python scripts/build_agent_layer.py --check
	python scripts/check_agent_layer.py
	python scripts/lint_internal_skills.py
	python scripts/check_waivers.py
	python scripts/run_trust_pipeline.py --check
	python scripts/run_hash_library.py --check
	python scripts/analyze_practice_cases.py --check
	python scripts/build_growth_report.py --check
	python scripts/validate_agent_trust.py
	python scripts/validate_growth.py
	python internal/agent-trust/build_profiles.py --batch 5 --check
	python internal/agent-trust/build_profiles.py --batch 6 --check
	python internal/agent-trust/build_coverage.py --check
	python internal/agent-trust/freeze_batch5_evidence.py --check
	python -m unittest discover -s tests/unit
	python -m pytest tests/unit -q --timeout=300
	python -m pytest packages/shared_schemas/tests -q --timeout=60

# 离线门禁 + 本机回环栈上的 integration。公开目录计数必须仍为 0。
check-local: check test-integration
