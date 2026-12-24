# Python Internship Projects

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white) ![CLI](https://img.shields.io/badge/Interface-CLI-0D9488?style=for-the-badge) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-6C63FF?style=for-the-badge)

Two command-line Python projects for practising structured programming, data structures, validation and basic analytics.

## Project 1 · Student Performance System

**File:** [student_performance_system.py](student_performance_system.py)

A menu-driven system for managing sample student records and analysing academic performance across Python, Mathematics and Statistics.

- Add, view, search, update and delete student records.
- Calculate totals, percentages, grades and pass/fail results (40 marks per subject).
- Generate class reports, subject-wise statistics and ranked student lists.
- Practise nested dictionaries, lists, tuples, functions, loops, validation and bubble sort.

Run it with:

```bash
python student_performance_system.py
```

Choose options 1–8 to explore the system, or 9 to exit. Eight sample records are loaded at startup. Choose 6 for a class report, 7 for subject analysis and 8 for the rank list.

## Project 2 · Expense & Split-Bill Tracker

**File:** [bill_tracker.py](bill_tracker.py)

A simple group expense tracker that records who paid, splits a bill among participants and calculates each person's net balance.

- Record the amount, payer, category and people sharing an expense.
- Split costs in whole cents and distribute rounding remainders consistently.
- Summarise overall spending, balances, categories and five recent expenses.
- Practise sets, dictionaries, `Counter`, `defaultdict`, `deque` and exception handling.

Run it with:

```bash
python bill_tracker.py
```

Choose 1 to add an expense, 2 to view the summary or 3 to quit. Example: one person pays $30 for three people; each person's share is $10. The payer has a +$20 balance and the other two each have a -$10 balance.

## Getting started

Install Python 3, download or clone this repository, then run either script from the project directory. No third-party Python packages are required.

```bash
git clone https://github.com/Prince-1771/python-internship-projects.git
cd python-internship-projects
```

Both projects store data in memory for the session; records are reset when the program exits. They are educational prototypes, not production financial or academic systems.

---
**Prince Patel** · [GitHub Profile](https://github.com/Prince-1771)
