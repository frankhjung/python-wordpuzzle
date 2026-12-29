#!/usr/bin/env make

SHELL := bash
.SHELLFLAGS := -euo pipefail -c
.DELETE_ON_ERROR:
MAKEFLAGS += --warn-undefined-variables

.PHONY: all check clean default doc help lint packages run security style tags test ty update version

.DEFAULT_GOAL := default

CTAGS    := $(shell command -v ctags 2>/dev/null || true)
SRCS     := wordpuzzle.py $(wildcard library/*.py tests/*.py)
COVERAGE := 90
TY       := uv run ty

BOLD   := \033[1m
CYAN   := \033[36m
GREEN  := \033[32m
YELLOW := \033[33m
RESET  := \033[0m

default: check test ## Default goal: check style and lint code, then run unit tests

all: default run ## Run all checks, then run against test data

help: ## Show this help message
	@printf "\n$(BOLD)$(YELLOW)Default goal:$(RESET) $(GREEN)$(.DEFAULT_GOAL)$(RESET)\n"
	@awk 'BEGIN {FS = ":.*##[ \t]*"; printf "\n$(BOLD)$(YELLOW)Usage:$(RESET)\n  make $(CYAN)<target>$(RESET)\n\n$(BOLD)$(YELLOW)Targets:$(RESET)\n"} /^[a-zA-Z_-]+:.*?##/ { printf "  $(CYAN)%-10s$(RESET) %s\n", $$1, $$2 }' $(MAKEFILE_LIST)
	@printf "\n$(BOLD)$(YELLOW)Environment:$(RESET)\n"
	@printf "  Initialise dependencies: $(GREEN)uv sync$(RESET)\n"
	@printf "  Run in virtualenv:       $(GREEN)uv run <command>$(RESET)\n"
	@printf "\n$(BOLD)$(YELLOW)CLI Help:$(RESET)\n"
	@uv run python -m wordpuzzle -h

check: tags style lint ty ## Check code style, lint, and types

tags: ## Generate ctags for vim
ifneq ($(CTAGS),)
	ctags --recurse -o tags $(SRCS)
endif

style: ## Format code with ruff
	uv run ruff format

lint: ## Lint and auto-fix code with ruff
	uv run ruff check \
		--output-format grouped \
		--fix $(SRCS)

ty: ## Check static typing with ty
	$(TY) check

security: ## Run bandit security scan
	uv run bandit --recursive library wordpuzzle.py

test: ## Run unit tests
	uv run pytest --verbose --cov-fail-under=$(COVERAGE)

doc: ## Create documentation
	mkdir -p public
	uv run pytest \
		--junitxml=public/pytest_report.xml \
		--html=public/pytest_report.html \
		--self-contained-html \
		--cov \
		--cov-report=xml \
		--cov-report=html:public/coverage \
		--cov-fail-under=$(COVERAGE)
	uv run pdoc library -o public

run: ## Run against test data
	uv run python wordpuzzle.py -s 7 -l cadevrsoi

packages: ## List installed package versions
	uv pip list

version: ## Show version
	uv run python wordpuzzle.py --version

update: ## Update dependencies
	uv pip list --outdated
	uv sync --upgrade

clean: ## Delete all generated files
	-$(RM) -r cover public .coverage coverage.xml .pytest_cache
	-$(RM) -r __pycache__ library/__pycache__ tests/__pycache__
	find . -path ./.venv -prune -o \( -name '*.pyc' -o -name '*.pyo' -o -name '*.py,cover' \) -delete
