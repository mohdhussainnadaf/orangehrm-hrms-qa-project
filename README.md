# OrangeHRM HRMS QA Testing Project

## Project Overview

This is a QA testing project based on the OrangeHRM HRMS demo application.

This project includes manual testing documentation and basic automation testing using Python, Playwright, and Pytest.

## Application Under Test

OrangeHRM Demo HRMS

Demo URL:
https://opensource-demo.orangehrmlive.com

## Demo Credentials

Username: Admin  
Password: admin123

## Modules Tested

- Login
- Dashboard
- PIM / Employee Management
- My Info
- Leave Management
- Time / Attendance
- Logout

## Manual Testing Documents

The docs folder contains:

- Requirement Document
- Test Scenarios
- Test Cases
- Bug Report
- RTM
- Test Summary Report

## Test Cases Covered

- TC_001: Login with valid credentials
- TC_002: Login with invalid password
- TC_003: Blank login validation
- TC_004: Dashboard verification
- TC_005: PIM employee search
- TC_006: Add employee
- TC_007: Add employee required field validation
- TC_008: My Info page verification
- TC_009: Leave module verification
- TC_010: Apply Leave validation
- TC_011: Leave List verification
- TC_012: Time / Attendance verification
- TC_013: Logout functionality

## Automation Testing

Automation test scripts are available in the tests folder.

Automated test cases:

- Login with valid credentials
- Login with invalid password

## Tools Used

- Manual Testing
- Python
- Playwright
- Pytest
- Pytest HTML Report
- OpenPyXL
- Excel
- GitHub

## How to Run Automation Tests

Install dependencies:

    pip install -r requirements.txt
    python -m playwright install chromium

Run tests:

    pytest

Run tests with browser visible:

    pytest --headed

Open HTML report:

    open reports/test_report.html

## Project Folder Structure

    orangehrm-hrms-qa-project
    ├── docs
    │   ├── 01_Requirement_Document.xlsx
    │   ├── 02_Test_Scenarios.xlsx
    │   ├── 03_Test_Cases.xlsx
    │   ├── 04_Bug_Report.xlsx
    │   ├── 05_RTM.xlsx
    │   └── 06_Test_Summary_Report.xlsx
    ├── pages
    │   └── login_page.py
    ├── tests
    │   └── test_login.py
    ├── screenshots
    ├── bug_evidence
    ├── reports
    ├── requirements.txt
    ├── pytest.ini
    └── README.md

## Final Result

Manual testing and basic automation testing completed successfully.

Automation test result:

    2 passed

## Resume Description

Performed manual and basic automation testing on OrangeHRM HRMS demo application. Tested modules such as Login, Dashboard, PIM, My Info, Leave, Time/Attendance, and Logout. Prepared requirement document, test scenarios, test cases, bug report, RTM, and test summary report. Automated login test cases using Python, Playwright, and Pytest with HTML reporting.
