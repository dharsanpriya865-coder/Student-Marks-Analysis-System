# Student Marks Analysis System Using Python

## 1. Project Overview
The Student Marks Analysis System is a beginner-friendly, menu-driven Python application. It accepts student details and subject marks, calculates academic performance, assigns a grade, determines pass/fail status, and displays student reports.

## 2. Objectives
- Develop a Python application to analyze student marks.
- Demonstrate variables, data types, conditionals, loops, functions, lists, and dictionaries.
- Calculate total and average marks.
- Determine grades and pass/fail status.
- Display subject-wise and overall performance reports.

## 3. Features
- Add student records.
- Accept marks for five subjects.
- Validate marks from 0 to 100.
- Calculate total, average, grade, and result.
- Apply a minimum pass mark of 35 in every subject.
- View an individual student report.
- View all students in a summary.
- Search by register number.
- Reject duplicate register numbers and invalid input.

## 4. Grade Criteria

| Average | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F |

**Pass rule:** A student passes only if every subject mark is at least 35. The overall grade is based on the average, while pass/fail is based on each subject mark.

## 5. Technology
- Python 3
- VS Code or Google Colab
- Python standard library
- `unittest` for automated testing

No third-party packages are required.

## 6. Python Concepts Demonstrated
- **Variables:** Store student names, register numbers, marks, totals, and averages.
- **Data types:** Strings, integers, floats, dictionaries, and lists.
- **Conditionals:** Grade assignment, validation, and pass/fail decisions.
- **Loops:** Menu repetition, subject input, and report generation.
- **Functions:** Separate reusable operations for calculations and reports.
- **Lists:** The subject list in `main.py`.
- **Dictionaries:** Subject marks and student records.

## 7. Project Structure

```text
Student-Marks-Analysis-System/
├── main.py
├── marks_analysis.py
├── README.md
├── requirements.txt
├── .gitignore
├── tests/
│   └── test_marks_analysis.py
└── screenshots/
    └── README.txt
```

## 8. Run the Application

1. Install Python 3.
2. Open this folder in VS Code.
3. Open the VS Code terminal.
4. Run:

```bash
python main.py
```

If your system uses the Python launcher, try:

```bash
py main.py
```

Choose an option from the menu and follow the prompts.

## 9. Run Automated Tests

From the project root, run:

```bash
python -m unittest discover -s tests -v
```

The tests cover total, average, grade boundaries, pass/fail, invalid marks, duplicate register numbers, student search, and performance calculations.

## 10. Sample Calculation

Marks:
- Python: 85
- Mathematics: 78
- English: 90
- Computer Science: 75
- Data Science: 88

Total = 416 / 500  
Average = 83.20%  
Grade = A  
Result = PASS

## 11. Limitations
Student records are held in memory while the application is running. They are not saved after the program exits. Persistent file or database storage can be added as a future enhancement.

## 12. Future Enhancements
- Save student records to a JSON or CSV file.
- Add edit and delete options.
- Add graphical user interface.
- Generate downloadable PDF reports.
- Add database storage.

## 13. Author
Add your name, college, and internship details before publishing the repository.
