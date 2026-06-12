# Password Strength Validator

A command-line tool that evaluates password strength against configurable security rules. Returns actionable feedback to help users build stronger passwords.

## Features

- Checks minimum length (12+ characters)
- Validates uppercase and lowercase letter usage
- Detects missing digits and special characters
- Flags passwords containing spaces

## Usage

```bash
python validator.py --password "YourPasswordHere"
```

**Example output — weak password:**
```
Password length must exceed 11 characters
Password must contain at least one uppercase letter
Password must contain at least one number
Password must contain at least one special character
```

**Example output — strong password:**
```
Strong Password
```

## Running Tests

```bash
python -m unittest test_validator.py
```

## Built With

- Python 3
- `re` — regex pattern matching
- `argparse` — command-line interface
- `unittest` — automated testing