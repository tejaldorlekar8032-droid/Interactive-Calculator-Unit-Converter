# Interactive-Calculator-Unit-Converter

**Project:** InternCircle Python Programming - Project 01  
**Level:** Beginner

## Features
- Addition, subtraction, multiplication, and division
- Safe number input using `while`, `try`, and `except`
- Kilometres/miles conversion
- Celsius/Fahrenheit conversion
- Kilograms/pounds conversion
- Currency conversion for INR, USD, EUR, and GBP
- Repeating menus until the user chooses to quit

## Requirements
- Python 3.10 or newer
- VS Code or IDLE (any Python editor is suitable)

## How to run
1. Open this folder in VS Code.
2. Open the terminal in the project folder.
3. Run:

   ```bash
   python calculator.py
   ```

## Currency-rate note
The currency converter uses **illustrative sample rates** stored in `CURRENCY_TO_INR` near the top of `calculator.py`. They are not live exchange rates. Change them to current rates before using the converter for real-world estimates.

## Suggested tests
1. Add `12` and `3`.
2. Subtract `3` from `12`.
3. Multiply `4` by `2.5`.
4. Divide `10` by `0` (should show a friendly message).
5. Enter letters when asked for a number (should ask again).
6. Convert `5 km` to miles.
7. Convert `25 C` to Fahrenheit.
8. Convert `2 kg` to pounds.
9. Enter an unsupported currency code (should show a friendly message).
10. Choose an invalid menu option, then choose Quit.

## Files
- `calculator.py` — complete Python program
- `README.md` — project overview and run instructions
