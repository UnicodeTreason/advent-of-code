# Advent Of Code

A place to store my solutions to Advent of Code problems.

## Solution Requirements

- Automatically cache puzzle inputs at an API safe rate
- Automatically test solutions using defined test cases
- Output solution using cached puzzle input

## Usage

### Using venv

```shell
python3 -m venv ./.venv_adventofcode
```

```shell
source ./.venv_adventofcode/bin/activate
```

### Installing Advent of Code Requirements

```shell
pip install -r requirements.txt
```

## Running Module

Run entire module

```shell
python3 -m adventofcode
```

Run specific day

```shell
python3 ./adventofcode/year2015/day01.py
```

### Testing

![Tests](https://github.com/UnicodeTreason/advent-of-code/actions/workflows/tests.yml/badge.svg)

Ensure requirements in place

```shell
pip install -r requirements_dev.txt
```

## pytest (Preferred)

Run all tests

```shell
pytest
```

Run a specific pytest test

**Note: [Output flavours](https://docs.pytest.org/en/7.1.x/how-to/output.html#modifying-python-traceback-printing)**

```shell
pytest tests/year2015/test_day01.py
```

Check coverage

```shell
pytest --cov=adventofcode --cov-report=term-missing tests/
```

## unittest

Run all unittest tests

```shell
python3 -m unittest discover -s tests/
```

Run a specific unittest test

```shell
python3 -m unittest tests/year2015/test_day01.py
```
