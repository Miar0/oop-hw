#!/usr/bin/env bash
set -e

if [ -z "$1" ]; then
    echo "Running all tests..."
    python -m pytest -v
else
    echo "Running tests for task $1..."
    python -m pytest -v "tests/test_task_0$1_"*.py
fi
