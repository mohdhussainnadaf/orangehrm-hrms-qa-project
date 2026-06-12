from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import os

os.makedirs("docs", exist_ok=True)

def style_sheet(ws):
    header_fill = PatternFill(start_color="BDD7EE", end_color="BDD7EE", fill_type="solid")

    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    for row in ws.iter_rows():
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)

    for column_cells in ws.columns:
        max_length = 0
        column = column_cells[0].column_letter
        for cell in column_cells:
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))
        ws.column_dimensions[column].width = min(max_length + 5, 45)

def save_workbook(filename, sheet_name, headers, rows):
    wb = Workbook()
    ws = wb.active
    ws.title = sheet_name
    ws.append(headers)

    for row in rows:
        ws.append(row)

    style_sheet(ws)
    wb.save(f"docs/{filename}")

requirements = [
    ["REQ_001", "User should be able to login with valid credentials", "Login", "High"],
    ["REQ_002", "System should show error message for invalid credentials", "Login", "High"],
    ["REQ_003", "Dashboard should be visible after successful login", "Dashboard", "High"],
    ["REQ_004", "Admin should be able to search employee records", "PIM / Employee Management", "Medium"],
    ["REQ_005", "Admin should be able to add a new employee", "PIM / Employee Management", "High"],
    ["REQ_006", "System should validate required fields while adding employee", "PIM / Employee Management", "High"],
    ["REQ_007", "User should be able to view personal information", "My Info", "Medium"],
    ["REQ_008", "User should be able to access leave module", "Leave", "High"],
    ["REQ_009", "System should validate required fields in leave form", "Leave", "High"],
    ["REQ_010", "User should be able to access attendance module", "Time / Attendance", "High"],
    ["REQ_011", "User should be able to logout successfully", "Logout", "High"],
]

save_workbook(
    "01_Requirement_Document.xlsx",
    "Requirements",
    ["Requirement ID", "Requirement Description", "Module", "Priority"],
    requirements
)

scenarios = [
    ["TS_001", "Login", "Verify login with valid credentials", "REQ_001", "High"],
    ["TS_002", "Login", "Verify login with invalid password", "REQ_002", "High"],
    ["TS_003", "Login", "Verify login with blank username and password", "REQ_002", "High"],
    ["TS_004", "Dashboard", "Verify dashboard after successful login", "REQ_003", "High"],
    ["TS_005", "PIM", "Verify employee search functionality", "REQ_004", "Medium"],
    ["TS_006", "PIM", "Verify add employee with valid details", "REQ_005", "High"],
    ["TS_007", "PIM", "Verify required field validation in add employee form", "REQ_006", "High"],
    ["TS_008", "My Info", "Verify My Info page is displayed", "REQ_007", "Medium"],
    ["TS_009", "Leave", "Verify Leave module is accessible", "REQ_008", "High"],
    ["TS_010", "Leave", "Verify Apply Leave page validation", "REQ_009", "High"],
    ["TS_011", "Leave", "Verify Leave List page is displayed", "REQ_008", "Medium"],
    ["TS_012", "Time", "Verify Attendance page is accessible", "REQ_010", "High"],
    ["TS_013", "Logout", "Verify logout functionality", "REQ_011", "High"],
]

save_workbook(
    "02_Test_Scenarios.xlsx",
    "Test Scenarios",
    ["Scenario ID", "Module", "Test Scenario", "Requirement ID", "Priority"],
    scenarios
)

test_cases = [
    [
        "TC_001", "Login", "TS_001", "Verify login with valid credentials",
        "OrangeHRM login page should be open",
        "1. Enter valid username\n2. Enter valid password\n3. Click Login",
        "Username: Admin\nPassword: admin123",
        "User should login successfully and Dashboard should be displayed",
        "", "Not Executed", "High", ""
    ],
    [
        "TC_002", "Login", "TS_002", "Verify login with invalid password",
        "OrangeHRM login page should be open",
        "1. Enter valid username\n2. Enter invalid password\n3. Click Login",
        "Username: Admin\nPassword: wrong123",
        "Invalid credentials message should be displayed",
        "", "Not Executed", "High", ""
    ],
    [
        "TC_003", "Login", "TS_003", "Verify login with blank fields",
        "OrangeHRM login page should be open",
        "1. Keep username blank\n2. Keep password blank\n3. Click Login",
        "Blank username and password",
        "Required validation message should be displayed",
        "", "Not Executed", "High", ""
    ],
    [
        "TC_004", "Dashboard", "TS_004", "Verify dashboard page after login",
        "User should be logged in",
        "1. Login with valid credentials\n2. Observe Dashboard page",
        "Valid credentials",
        "Dashboard page should display successfully",
        "", "Not Executed", "High", ""
    ],
    [
        "TC_005", "PIM", "TS_005", "Verify employee search by name",
        "User should be logged in",
        "1. Click PIM\n2. Enter employee name\n3. Click Search",
        "Employee name",
        "Matching employee records should be displayed",
        "", "Not Executed", "Medium", ""
    ],
    [
        "TC_006", "PIM", "TS_006", "Verify add employee with valid details",
        "User should be logged in",
        "1. Click PIM\n2. Click Add Employee\n3. Enter first name\n4. Enter last name\n5. Click Save",
        "First Name: Test\nLast Name: User",
        "Employee should be added successfully",
        "", "Not Executed", "High", ""
    ],
    [
        "TC_007", "PIM", "TS_007", "Verify required field validation while adding employee",
        "User should be logged in",
        "1. Click PIM\n2. Click Add Employee\n3. Keep required fields blank\n4. Click Save",
        "Blank required fields",
        "Required validation message should be displayed",
        "", "Not Executed", "High", ""
    ],
    [
        "TC_008", "My Info", "TS_008", "Verify My Info page",
        "User should be logged in",
        "1. Click My Info\n2. Observe personal details page",
        "Valid user session",
        "Personal details page should be displayed",
        "", "Not Executed", "Medium", ""
    ],
    [
        "TC_009", "Leave", "TS_009", "Verify Leave module opens",
        "User should be logged in",
        "1. Click Leave menu",
        "Valid user session",
        "Leave page should open successfully",
        "", "Not Executed", "High", ""
    ],
    [
        "TC_010", "Leave", "TS_010", "Verify Apply Leave validation",
        "User should be logged in",
        "1. Click Leave\n2. Click Apply\n3. Submit without mandatory data",
        "Blank leave form",
        "Validation message should be displayed",
        "", "Not Executed", "High", ""
    ],
    [
        "TC_011", "Leave", "TS_011", "Verify Leave List page",
        "User should be logged in",
        "1. Click Leave\n2. Click Leave List\n3. Search leave records",
        "Date range / status",
        "Leave records should be displayed based on filter",
        "", "Not Executed", "Medium", ""
    ],
    [
        "TC_012", "Time", "TS_012", "Verify Attendance page",
        "User should be logged in",
        "1. Click Time\n2. Click Attendance\n3. Open Punch In/Out",
        "Valid user session",
        "Attendance Punch In/Out page should be displayed",
        "", "Not Executed", "High", ""
    ],
    [
        "TC_013", "Logout", "TS_013", "Verify logout functionality",
        "User should be logged in",
        "1. Click user profile dropdown\n2. Click Logout",
        "Valid user session",
        "User should logout and login page should be displayed",
        "", "Not Executed", "High", ""
    ],
]

save_workbook(
    "03_Test_Cases.xlsx",
    "Test Cases",
    [
        "Test Case ID", "Module", "Scenario ID", "Test Case Description",
        "Pre-condition", "Test Steps", "Test Data", "Expected Result",
        "Actual Result", "Status", "Priority", "Comments"
    ],
    test_cases
)

bugs = [
    [
        "BUG_SAMPLE_001",
        "Login",
        "Sample bug: Invalid login message alignment issue",
        "1. Open OrangeHRM login page\n2. Enter invalid credentials\n3. Click Login",
        "Invalid credentials message should be clearly visible",
        "Update actual result after real testing",
        "Low",
        "Medium",
        "Draft",
        "bug_evidence/BUG_SAMPLE_001.png"
    ]
]

save_workbook(
    "04_Bug_Report.xlsx",
    "Bug Report",
    [
        "Bug ID", "Module", "Bug Title", "Steps to Reproduce",
        "Expected Result", "Actual Result", "Severity", "Priority",
        "Status", "Screenshot Path"
    ],
    bugs
)

rtm = [
    ["REQ_001", "Valid login", "TC_001", "Not Executed"],
    ["REQ_002", "Invalid login validation", "TC_002, TC_003", "Not Executed"],
    ["REQ_003", "Dashboard visibility", "TC_004", "Not Executed"],
    ["REQ_004", "Employee search", "TC_005", "Not Executed"],
    ["REQ_005", "Add employee", "TC_006", "Not Executed"],
    ["REQ_006", "Add employee validation", "TC_007", "Not Executed"],
    ["REQ_007", "View personal information", "TC_008", "Not Executed"],
    ["REQ_008", "Leave module access", "TC_009, TC_011", "Not Executed"],
    ["REQ_009", "Leave form validation", "TC_010", "Not Executed"],
    ["REQ_010", "Attendance module", "TC_012", "Not Executed"],
    ["REQ_011", "Logout", "TC_013", "Not Executed"],
]

save_workbook(
    "05_RTM.xlsx",
    "RTM",
    ["Requirement ID", "Requirement", "Mapped Test Cases", "Status"],
    rtm
)

summary = [
    ["Project Name", "OrangeHRM HRMS QA Testing Project"],
    ["Application Under Test", "OrangeHRM Demo HRMS"],
    ["Testing Type", "Manual Testing + Basic Automation Testing"],
    ["Modules Covered", "Login, Dashboard, PIM, My Info, Leave, Time, Logout"],
    ["Total Requirements", "11"],
    ["Total Test Scenarios", "13"],
    ["Total Manual Test Cases", "13"],
    ["Total Automation Test Cases", "2"],
    ["Total Bugs", "Update after real execution"],
    ["Project Status", "In Progress"],
    ["Tester Name", "Your Name"],
    ["Final Conclusion", "Manual test documents and automation framework are prepared. Execute test cases and update actual results."],
]

save_workbook(
    "06_Test_Summary_Report.xlsx",
    "Test Summary",
    ["Field", "Details"],
    summary
)

print("Manual QA documents created successfully inside docs folder.")
