SHELL := /bin/bash

# Emplacements
PYTHON := $(shell which python3)
ROOT := $(CURDIR)
EXPECTED_DIR := $(ROOT)/tests/cli_expected
ACTUAL_DIR := $(ROOT)/tests/cli_python_actual

.PHONY: all expected actual compare test clean help

all: test

help:
	@echo "Makefile targets:"
	@echo "  make expected   - generate expected outputs from COBOL binary"
	@echo "  make actual     - run Python runner to produce actual outputs"
	@echo "  make compare    - compare expected and actual outputs"
	@echo "  make test       - expected + actual + compare"
	@echo "  make clean      - remove generated output files"

expected:
	@echo "Generating expected outputs (COBOL)..."
	@scripts/cli_tests/run_cli_tests.sh

actual:
	@echo "Generating actual outputs (Python runner)..."
	@PYTHONPATH=$(ROOT) $(PYTHON) scripts/cli_tests/run_python_runner.py

compare:
	@echo "Comparing expected vs actual..."
	@scripts/cli_tests/compare_cli_to_python.sh

test: expected actual compare

clean:
	@echo "Cleaning generated files..."
	@rm -f $(EXPECTED_DIR)/*.expected.txt || true
	@rm -f $(ACTUAL_DIR)/*.actual.txt || true
	@echo "Done."
