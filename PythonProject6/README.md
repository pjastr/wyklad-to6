### Selenium Page Object Model with pytest (Sauce Demo)

This is a complete, minimal-yet-solid example of the Page Object Model (POM) implemented with Selenium and pytest.
It uses the public demo site https://www.saucedemo.com/ as the application under test.

#### Key Features
- Page Object Model structure (pages + components) with a shared `BasePage`.
- `pytest` fixtures for WebDriver lifecycle and configuration.
- Browser selection via `--browser` (Chrome, Edge) and `--headless` CLI flags.
- Uses Selenium Manager (built into Selenium 4) to auto-download and manage browser drivers — no external driver manager needed.
- Example end-to-end tests: login, add to cart, sorting, logout.

#### Requirements
- Python 3.10+
- Google Chrome or Microsoft Edge installed (choose with `--browser`).

#### Setup
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
```

#### How to run
- Quick run (Chrome, headless):
```bash
pytest -m smoke --browser=chrome --headless
```

- Full regression (headed browser):
```bash
pytest -m regression --browser=chrome -ra
```

- Use Edge:
```bash
pytest -m smoke --browser=edge --headless
```

- Show live browser (no `--headless`):
```bash
pytest -k test_add_to_cart --browser=chrome -v
```

#### HTML Test Report (pytest-html-reporter)
- This project is configured to generate an HTML report on every `pytest` run using `pytest-html-reporter`.
- By default, the report is written to the `reports` directory with the title "Test Report" (configured in `pytest.ini`).

Run tests (example):
```bash
pytest -m smoke --browser=chrome --headless
```
After the run, open the report:
- Windows: open `reports\\index.html` in File Explorer, or
```bash
start reports\\index.html
```

Customize the output directory or title:
```bash
pytest --html-report=reports\\ui --title="CI Run Report"
```

Note: Default options are set in `pytest.ini` under `addopts`.

#### Code Coverage (pytest-cov)
This project is configured to collect test coverage with `pytest-cov` and generate an HTML report automatically on each test run.

- Run tests with coverage (example):
```bash
pytest -m smoke --browser=chrome --headless
```

- Where to find the coverage HTML report:
  - Directory: `coverage_html`
  - Open on Windows:
    ```bash
    start coverage_html\index.html
    ```

- What is measured:
  - Coverage is collected for the `pages` package.
  - Branch coverage is enabled.
  - A terminal summary with missing lines is displayed (use `-q` in `pytest.ini` to keep output concise).

- Customize coverage (optional examples):
  - Change measured package/module:
    ```bash
    pytest --cov=pages.components
    ```
  - Produce XML (e.g., for CI):
    ```bash
    pytest --cov=pages --cov-report=xml:coverage.xml
    ```

#### Project Structure
```
.
├─ pages/
│  ├─ __init__.py
│  ├─ base_page.py
│  ├─ components/
│  │  ├─ __init__.py
│  │  └─ header.py
│  ├─ login_page.py
│  ├─ inventory_page.py
│  └─ cart_page.py
├─ tests/
│  ├─ __init__.py
│  ├─ conftest.py
│  ├─ test_login.py
│  ├─ test_add_to_cart.py
│  ├─ test_sorting.py
│  └─ test_logout.py
├─ docs/
│  └─ source/
│     ├─ conf.py
│     ├─ index.rst
│     └─ api/
│        ├─ index.rst
│        └─ pages.rst
├─ pytest.ini
├─ requirements.txt
└─ README.md
```

#### Documentation (Sphinx)
This project includes Sphinx configuration to generate API docs from Python docstrings.

- Install dependencies (includes Sphinx and the Read the Docs theme):
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

- Build HTML docs (Windows PowerShell):
```bash
sphinx-build -b html docs\source docs\build\html
```

- Open the docs:
```bash
start docs\build\html\index.html
```

If you edit or add docstrings, run the same build command again to regenerate the docs.

#### Notes on the Demo Site
Sauce Demo provides multiple user accounts. These tests use the standard valid credentials:
- username: `standard_user`
- password: `secret_sauce`

If the site is slow, the `BasePage` uses smart waiting (`WebDriverWait`) to make tests more reliable.

#### Extending
- Add new Pages by inheriting from `BasePage` and putting page-specific locators and behaviors in a dedicated class.
- Keep tests thin: only orchestrate page objects and perform assertions; put interactions in page classes.


