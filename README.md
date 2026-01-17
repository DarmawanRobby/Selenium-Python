# Selenium Python Template

A robust and structured Selenium automation testing framework built with Python. This template provides a clean architecture for browser automation testing with support for multiple testing frameworks and reporting tools.

## 🚀 Features

- **Modular Structure**: Clean separation between test cases, helper functions, and configurations
- **Multiple Testing Frameworks**: Support for both `pytest` and `unittest`
- **Rich Reporting**: Generate HTML and Allure test reports
- **Reusable Components**: Pre-built helper functions for common Selenium operations
- **Configuration Management**: Centralized configuration via `config.json`
- **Cross-browser Support**: Chrome browser automation (easily extensible)

## 📁 Project Structure

```
Selenium Python Template/
├── config.json              # Application configuration
├── requirements.txt         # Python dependencies
├── setup.txt               # Setup instructions
├── lib/
│   ├── __init__.py
│   └── func.py             # Reusable helper functions
├── TestSuite/
│   ├── __init__.py
│   └── branda.py           # Example test case
├── report/                  # Test reports directory
│   ├── hasil_test_*.html   # HTML test reports
│   └── allure-results/     # Allure test results
└── README.md               # This file
```

## 🛠️ Prerequisites

- Python 3.7+
- Google Chrome browser
- ChromeDriver (auto-managed or custom path)

## 📦 Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd Selenium\ Python\ Template/
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install selenium pytest allure-pytest html-testRunner
   ```

3. **Configure ChromeDriver** (if not using automatic management):
   - Place ChromeDriver in your PATH, or
   - Set the path in `config.json`

## ⚙️ Configuration

Edit `config.json` to customize your test environment:

```json
{
    "set": {
        "app_url": "https://your-application-url.com/",
        "chromedriver_path": "/path/to/chromedriver"
    }
}
```

| Parameter | Description |
|-----------|-------------|
| `app_url` | Base URL of the application to test |
| `chromedriver_path` | Custom path to ChromeDriver (leave empty for auto-detection) |

## 📝 Usage

### Running Tests with Unittest

```bash
# Run all tests in TestSuite
python -m TestSuite.branda

# Or run directly
python TestSuite/branda.py
```

### Running Tests with Pytest

```bash
# Run all tests
pytest

# Run specific test file
pytest TestSuite/branda.py

# Run with verbose output
pytest -v

# Generate Allure report
pytest --alluredir=report/allure-results
```

### Generating Reports

#### HTML Test Report
HTML reports are automatically generated in the `report/` directory when running with `HtmlTestRunner`.

#### Allure Report
```bash
# Generate Allure HTML report
allure generate report/allure-results -o report/allure-html

# Serve Allure report
allure serve report/allure-results
```

## 📚 Library Functions

The `lib/func.py` module provides reusable helper functions:

### `rd.open_browser()`
Opens a new Chrome browser instance and navigates to the configured URL.

```python
driver = rd.open_browser()
```

### `rd.input_text(driver, locator, text, timeout, label=None)`
Inputs text into a specified element with explicit wait.

```python
rd.input_text(driver, "//input[@placeholder='Email']", "test@example.com", 10, "Email")
```

| Parameter | Description |
|-----------|-------------|
| `driver` | WebDriver instance |
| `locator` | XPath locator for the element |
| `text` | Text to input |
| `timeout` | Maximum wait time in seconds |
| `label` | Optional label for logging |

### `rd.click_dropdown_menu(driver, linktext, dropdown_item, label=None)`
Clicks a dropdown menu item.

```python
rd.click_dropdown_menu(driver, "Menu", "//a[contains(@class,'dropdown-item')]", "Dropdown")
```

## 📖 Example Test Case

```python
import unittest
from lib.func import rd
import allure

class TestExample(unittest.TestCase):
    @allure.title("Test Case Description")
    def test_sample(self):
        driver = rd.open_browser()
        
        with allure.step("Perform action"):
            rd.input_text(driver, "//input[@name='search']", "test", 10, "Search")
        
        driver.quit()
```

## 🧪 Writing Your Own Tests

1. Create a new test file in the `TestSuite/` directory
2. Import required modules:
   ```python
   import unittest
   from lib.func import rd
   from selenium.webdriver.common.by import By
   import allure
   ```
3. Create test classes extending `unittest.TestCase`
4. Use `@allure.title()` to describe your test
5. Use `with allure.step()` for detailed reporting

## 📊 Reports

Reports are generated in the `report/` directory:
- **HTML Reports**: `report/hasil_test_*.html`
- **Allure Results**: `report/allure-results/`

## 🔧 Customization

### Adding New Helper Functions

Extend the `rd` class in `lib/func.py`:

```python
class rd():
    @staticmethod
    def custom_function(driver, params):
        # Your implementation
        pass
```

### Supporting Other Browsers

Modify `rd.open_browser()` in `lib/func.py`:

```python
def open_browser(browser='chrome'):
    if browser == 'chrome':
        driver = webdriver.Chrome()
    elif browser == 'firefox':
        driver = webdriver.Firefox()
    # ...
```

## 📄 License

This project is open source and available for personal and commercial use.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📞 Support

For questions or issues, please open an issue in the repository.

---

**Happy Testing! 🎯**

