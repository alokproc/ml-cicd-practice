# ml-cicd-practice

Practice repository for the Udacity *Machine Learning DevOps Engineer* nanodegree (Course 4, Lesson 5: CI/CD).

- `slicing.py` – F1 score overall and per data slice (from the performance-testing lesson).
- `tests/` – pytest unit tests.
- `.github/workflows/` – GitHub Actions:
  - **Python application** (Python tag): installs dependencies, lints with flake8 and runs pytest on every push and pull request.
  - **Labeler / greetings** (Automation tag): automatically handles new issues and pull requests.

Run locally:

```bash
pip install -r requirements.txt flake8
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
pytest -v
```
