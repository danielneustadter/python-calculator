# Python Calculator

A simple, safe command-line calculator. No dependencies — just Python 3.

## Usage

Interactive mode:

```
python calculator.py
```

```
calc> 2 + 3 * 4
14
calc> (1 + 2) ** 3
27
calc> quit
```

One-shot mode:

```
python calculator.py "15 / 4"
3.75
```

## Supported operations

`+`  `-`  `*`  `/`  `//` (floor divide)  `%` (modulo)  `**` (power), plus parentheses and negative numbers.

Expressions are parsed with Python's `ast` module and only arithmetic
operations are allowed, so there is no risk of arbitrary code execution.

## Tests

```
python test_calculator.py
```
