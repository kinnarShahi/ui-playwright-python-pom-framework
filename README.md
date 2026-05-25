# Playwright Python Automation Framework (WIP)

I built this framework to sharpen my Playwright automation skills and to mirror the kind of structure I’ve used in real SDET roles. It’s still evolving, and I’m improving it as I learn more.

A scalable UI automation framework built with:
- Playwright (Python)
- Pytest
- Page Object Model (POM)

This repository combines clean automation architecture, reusable components, and QA best practices.

## 🚀 Key Features

- **Playwright (Python)**: fast, modern browser automation with cross-browser support
- **Page Object Model (POM)**: page classes contain method, actions and assertions only
- **Locator separation**: selectors are stored in dedicated selector classes
- **Custom element factory**: reusable UI components such as `BaseElement`, `Button`, 
`Title` (WIP)
- **Clean test design**: tests delegate verification to page objects
## Future Inhancement 

- **Allure reporting**: interactive test reports with steps and screenshots
- **GitHub Actions**: CI workflow that runs tests on push/PR and uploads reports


## 🧭 Manual Testing Expertise
This framework is built with strong manual QA principles, helping to ensure realistic test coverage and stable automation.

### Manual Testing Capabilities
- Functional testing: end-to-end workflows and UI behavior
- Regression testing: maintaining stable suites and protecting key areas
- Exploratory testing: finding edge cases through user-centered validation
- Test planning: clear test cases, scenarios, and reproducible defects
- Agile collaboration: working with stories, developers, and product owners

### Benefits for Automation
- Better coverage through realistic scenarios
- Higher defect detection with user-focused validation
- Stronger understanding of application behavior

---

## 📁 Project Structure

```
python-playwright/
├── .github/
│   └── workflow.yml (WIP)
├── common_utils/
│   └── page_factory/
│       ├── base_element.py
│       ├── button.py
│       ├── title.py
├── page_object/
│   ├── element_selector/
│   │   └── login_selectors.py
│   └── pages/
│       ├── base_page.py
│       └── login_page.py
├── tests/
│   ├── test_cases/
│   │   └── test_login.py
│   └── test_data/
├── conftest.py
├── pytest.ini  (WIP)
└── requirements.txt 
```

---
👤 Author
Kinnari  
Senior SDET / Automation Engineer
Expert in Playwright, Python, POM, CI/CD, Manual Testing, and scalable automation frameworks.

