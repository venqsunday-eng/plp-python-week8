# Personal Mini-Toolkit

A beginner-friendly, menu-driven Python program that brings four small everyday tools together in one application.

## Tools included

1. **Grade Checker** — accepts a score from 0 to 100 and displays the matching grade.
2. **Number Analyzer** — collects numbers and reports the total, average, largest, and smallest values.
3. **Shopping List** — lets the user add, view, and remove items while the program is running.
4. **Mini Calculator** — performs addition, subtraction, multiplication, and division.

## How to run

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python toolkit.py
   ```

   On some Windows computers, use:

   ```powershell
   py toolkit.py
   ```

5. Enter a menu number and follow the instructions. Choose **5. Quit** to close the program.

## Python concepts practiced

- `while` and `for` loops
- Mutable lists with `append()` and `pop()`
- `if`, `elif`, and `else` decisions
- Input validation and `try/except`
- Functions and f-strings

## Reflection

The hardest part was planning how the main menu would connect to each separate tool without making the program confusing. The longest bug to work through was handling invalid input, because text entered where a number was expected could stop a tool unexpectedly. I used `try/except` to catch those conversion errors and let the program continue safely. I also checked that the shopping list could be changed by adding and removing items. Building the number analyzer helped me understand how a loop can collect several values into one list. If I had one more week, I would add a feature that saves the shopping list to a file so it is still available after the program closes.
