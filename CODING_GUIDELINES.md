# Coding Standards

## 1. Project Structure
- Use `src/` layout
- Keep modules small and focused

## 2. Naming Conventions
- Files: snake_case
- Classes: PascalCase
- Functions: snake_case

## 3. Formatting
- Follow Black (line-length: 88)
- No manual formatting

## 4. Type Safety
- All functions must use type hints

## 5. Testing
- Use pytest
- Tests must be in `tests/`
- All modules should have tests

## 6. Code Quality
- flake8 for linting
- mypy for type checking
- bandit for security

## 7. CI/CD
- All checks must pass before merge
