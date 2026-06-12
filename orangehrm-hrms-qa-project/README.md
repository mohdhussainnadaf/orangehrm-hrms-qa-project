# OrangeHRM HRMS QA Testing Project

## Project Overview
This is a QA portfolio project based on the OrangeHRM demo HRMS application.

The project includes:
- Manual testing documents
- Test scenarios
- Test cases
- Bug report
- RTM
- Test summary report
- Basic automation testing using Python, Playwright, and Pytest

## Application Under Test
OrangeHRM Demo HRMS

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

## Automation Testing
The tests folder contains automation test cases.

Automated scenarios:
- Login with valid credentials
- Login with invalid password

## Tools Used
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

## Project Status
In Progress / Completed after manual execution.
