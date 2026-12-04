# FizzBuzz Pipeline
[![FizzBuzz CI](https://github.com/sloniecki/fizzbuzz-pipeline/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/sloniecki/fizzbuzz-pipeline/actions/workflows/ci.yml)
A Python implementation of FizzBuzz with an automated, reusable CI pipeline.

## Requirements

- Python 3.12
- Git

## Installation

```bash
python -m pip install -r requirements-dev.txt
```

## Run the application

```bash
python -m src.fizzbuzz
```

The application prints numbers from 1 to 100, replacing multiples of 3 with Fizz, multiples of 5 with Buzz, and multiples of both with FizzBuzz.

## Testing

```bash
python -m pytest --cov=src --cov-branch --cov-report=term-missing --cov-fail-under=100
```

## Code Quality

```bash
python -m ruff check .
python -m ruff format --check .
```

## CI Pipeline

GitHub Actions automates three validation stages:

1. **Python Validation** – formatting, linting, unit tests and 100% coverage threshold.
2. **Runtime Validation** – application execution.
3. **Quality Gate** – verification of all preceding job results.




## Estimation

Initial estimate: **3 Story Points**, using the Fibonacci scale.

## Future Improvements

Proposed improvements are documented in [backlog-refinement.txt](backlog-refinement.txt).