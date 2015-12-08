ROOT_DIR := $(shell dirname $(realpath $(lastword $(MAKEFILE_LIST))))
VIRTUALENV_DIR ?= virtualenv
ST2_REPO_PATH ?= /tmp/st2
ST2_REPO_BRANCH ?= master
CHANGED_FILES := $(shell $(ROOT_DIR)/scripts/git-changes files)
CHANGED_DIRECTORIES := $(shell $(ROOT_DIR)/scripts/git-changes directories)
CHANGED_PACKS := $(shell $(ROOT_DIR)/scripts/git-changes packs)
CHANGED_PY := $(shell ${ROOT_DIR}/scripts/git-changes py)
CHANGED_YAML := $(shell $(ROOT_DIR)/scripts/git-changes yaml)
CHANGED_JSON := $(shell $(ROOT_DIR)/scripts/git-changes json)

export ST2_REPO_PATH ROOT_DIR

# All components are prefixed by st2
COMPONENTS := $(wildcard /tmp/st2/st2*)

.PHONY: all
all: requirements lint

.PHONY: lint
lint: requirements flake8 pylint configs-check metadata-check

.PHONY: pylint
pylint: requirements .clone_st2_repo .pylint

.PHONY: packs-tests
packs-tests: requirements .clone_st2_repo .packs-tests

.PHONY: .pylint
.pylint:
	@echo
	@echo "==================== pylint ===================="
	@echo
	# Scans directory for all changes in current branch from master, and filters out only packs that have changed.
	. $(VIRTUALENV_DIR)/bin/activate; for pack in "$(CHANGED_PACKS)"; do if [ -n "$$pack" ]; then scripts/pylint-pack.sh $(ROOT_DIR)/$$pack; fi; done

.PHONY: flake8
flake8: requirements
	@echo
	@echo "==================== flake8 ===================="
	@echo
	# Scans directory for all changes in current branch from master, and filters out only python files that have changed.
	. $(VIRTUALENV_DIR)/bin/activate; for file in "${CHANGED_PY}"; do if [ -n "$$pack" ]; then flake8 --config ./.flake8 $(ROOT_DIR)/$$file; fi; done

.PHONY: configs-check
configs-check: requirements
	@echo
	@echo "==================== configs-check ===================="
	@echo
	. $(VIRTUALENV_DIR)/bin/activate; for file in "$(CHANGED_YAML)"; do if [ -n "$$file" ]; then ./scripts/validate-yaml-file.sh $(ROOT_DIR)/$$file; fi; done
	. $(VIRTUALENV_DIR)/bin/activate; for file in "$(CHANGED_JSON)"; do if [ -n "$$file" ]; then ./scripts/validate-json-file.sh $(ROOT_DIR)/$$file; fi; done

.PHONY: metadata-check
metadata-check: requirements
	@echo
	@echo "==================== metadata-check ===================="
	@echo
	. $(VIRTUALENV_DIR)/bin/activate; for file in "$(CHANGED_PACKS)"; do if [ -n "$$pack" ]; then ${ROOT_DIR}/scripts/validate-pack-metadata-exists.sh $(ROOT_DIR)$$pack; fi; done

.PHONY: .packs-tests
.packs-tests:
	@echo
	@echo "==================== packs-tests ===================="
	@echo
	. $(VIRTUALENV_DIR)/bin/activate; for pack in "$(CHANGED_PACKS)"; do if [ -n "$$pack" ]; then $(ST2_REPO_PATH)/st2common/bin/st2-run-pack-tests -x -p $$pack; fi; done

.PHONY: .clone_st2_repo
.clone_st2_repo:
	@echo
	@echo "==================== cloning st2 repo ===================="
	@echo
	@rm -rf /tmp/st2
	@git clone https://github.com/StackStorm/st2.git --depth 1 --single-branch --branch $(ST2_REPO_BRANCH) /tmp/st2

.PHONY: requirements
requirements: virtualenv
	@echo
	@echo "==================== requirements ===================="
	@echo
	. $(VIRTUALENV_DIR)/bin/activate && $(VIRTUALENV_DIR)/bin/pip install --upgrade pip
	. $(VIRTUALENV_DIR)/bin/activate && $(VIRTUALENV_DIR)/bin/pip install --cache-dir $(HOME)/.pip-cache -q -r requirements-dev.txt

.PHONY: virtualenv
virtualenv: $(VIRTUALENV_DIR)/bin/activate
$(VIRTUALENV_DIR)/bin/activate:
	@echo
	@echo "==================== virtualenv ===================="
	@echo
	test -d $(VIRTUALENV_DIR) || virtualenv --no-site-packages $(VIRTUALENV_DIR)
