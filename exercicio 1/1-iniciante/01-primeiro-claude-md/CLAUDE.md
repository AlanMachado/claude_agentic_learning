---
description: "temperature degrees conversor"
---

# Temperature degrees conversor

The project contains functions in the conversor folder to convert temperature degrees from celsius to fahrenheit, fahrenheit to celsius and celsius to kelvin.

# Dependencies

pytest >= 8
ruff >= 0.6

The document requirements-dev.txt contains all the packages that this project needs.

## instalation

pip install -r requirements-dev.txt

# Tests

To run all tests from inside the folder tests run the command, this runs all test_*.py or *_test.py files
```bash
pytest
```

To run specific tests follow the pattern pytest path/to/test_*.py or pytest path/to/*_test.py
```bash
pytest path/to/test_file.py
```

# Lint

To run the lint with ruff on the current directory
```bash
ruff check .
```

To run the lint with ruff on specific files
```bash
ruff check path/to/file.py
```

## More Ruff commands 
To automaticaly fix the code.
```bash
ruff check --fix .
```

To format the code.
```bash
ruff format .
```

# Code 
- All code created must have tests
- Code test coverage for each file must be at least 80%
- Run tests before commit any change and after install all dependencies
- Add docstring documentation on every file at the top
