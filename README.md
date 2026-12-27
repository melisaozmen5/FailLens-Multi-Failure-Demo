# Calculator multi-failure demo

Synthetic FailLens AI V2 test project. Use a new, separate GitHub repository.
Place calculator.py, tests/, requirements.txt, .github/ and this file at the repository root.

Run with Python 3.11 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m pytest -q --junitxml=pytest.xml
```

Expect three failures and two passing addition controls. Each correction changes only one return expression.

| Test | Initial value | Expected | Independent correction |
| --- | ---: | ---: | --- |
| test_subtract | 13 | 5 | `return a - b` |
| test_multiply | 9 | 18 | `return a * b` |
| test_divide | 36 | 4 | `return a / b` |

V2 currently supports automatic operator corrections for addition, subtraction and multiplication only.
Use the original failing run for both supported repair attempts. Division demonstrates an unsupported
repair. Introducing a division expression also puts the module outside the current validator.

GitHub Actions should mark the initial run failed and upload pytest.xml as pytest-report.
Do not upload generated XML or virtual environments.
