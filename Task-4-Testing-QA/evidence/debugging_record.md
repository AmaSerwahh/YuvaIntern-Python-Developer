# Debugging and inspection record

I ran the whole test suite with Python 3.13 using the standard `unittest` runner. The tests passed. While reviewing the saved invalid-input screenshot, I noticed a real usability issue: entering `abc` displayed Python's raw conversion error instead of a message written for the user. The test still retried successfully, but the message was less friendly than the range message.

I fixed the interactive message by separating conversion from grade-range validation. Text that cannot be converted now prints `Please enter a valid number.`; valid numeric values still go through `Student.add_grade`, which checks finiteness and the inclusive range 0–100. Checking finiteness matters because Python can parse `nan` and `inf` as floats; a range-only comparison does not reject NaN reliably. I strengthened the integration and system tests to check both messages and confirm that only a valid grade is saved.

The screenshot `04_invalid_grade_retry.png` records the real behavior before this small fix. The updated test output records the rerun after the fix. No debugger breakpoint session was necessary; this was inspection and test-based debugging, not a claim that an interactive debugger was used.
