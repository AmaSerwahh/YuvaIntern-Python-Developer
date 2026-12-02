from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "Task4_Testing_QA_Report.docx"
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(.7)
sec.bottom_margin = Inches(.7)
sec.left_margin = Inches(.75)
sec.right_margin = Inches(.75)

styles = doc.styles
styles['Normal'].font.name = 'Aptos'
styles['Normal'].font.size = Pt(10.5)
styles['Normal'].paragraph_format.space_after = Pt(6)
for name, size, color in [('Title', 24, '17365D'), ('Heading 1', 16, '17365D'), ('Heading 2', 12, '2F5597')]:
    styles[name].font.name = 'Aptos Display'
    styles[name].font.size = Pt(size)
    styles[name].font.color.rgb = RGBColor.from_string(color)

title = doc.add_paragraph(style='Normal')
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title_run = title.add_run('Task 4 Testing and Quality Assurance')
title_run.bold = True
title_run.font.name = 'Aptos Display'
title_run.font.size = Pt(24)
title_run.font.color.rgb = RGBColor(0, 0, 0)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run('YuvaIntern Python Developer Fresher Internship\n').bold = True
p.add_run('Application: OOP Student Management System  |  Evidence reviewed: 2 December 2026')

def heading(text, level=1): doc.add_heading(text, level=level)
def para(text): doc.add_paragraph(text)
def bullets(items):
    for item in items: doc.add_paragraph(item, style='List Bullet')
def code(text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(.18)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_together = True
    r = p.add_run(text)
    r.font.name = 'Consolas'; r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(35, 55, 75)

heading('1 Introduction')
para('I tested a beginner-level Student Management System based on my Task 2 OOP program. I used Python’s built-in unittest library and exercised both the individual Student class and the menu program. On the recorded run, all 13 automated checks passed. The tests cover expected use and invalid inputs, while a short timing exercise records how a simple list search behaves with 10,000 records. This report presents the code and results as evidence, and explains what I learned from them.')
heading('2 Application under test and scope')
para('The original program stores each student’s name, ID, course, and grades in a Student object. A list stores registered students; functions add students, add grades, display records, and run the menu. I retained that beginner-friendly structure and saved a baseline copy at baseline/oop_student_management_system.py. The Task 4 copy adds blank-field and duplicate-ID checks, puts grade validation in Student.add_grade, and uses a main guard so tests can import the module without starting the menu.')
para('The application is an in-memory learning exercise. It is not a production-ready student records service because it has no persistent storage, authentication, or privacy controls. The assignment asks us to demonstrate reliability and maintainability; the evidence here supports the tested behaviors within this small project, not production deployment.')
heading('3 Testing approach')
bullets(['Unit tests check individual Student behavior and printed details.', 'Integration tests connect registration, the shared student list, grade entry, averaging, and display.', 'System tests launch the complete program in a separate Python process and provide menu input.', 'Acceptance checks replay realistic user stories through the program. They are scripted checks by me, not an independent user study.', 'Boundary and error checks cover 0, 100, values outside the range, non-numeric input, empty collections, unknown IDs, duplicate IDs, and invalid menu choices.'])
heading('4 Unit testing')
para('I tested an empty grade list because a new student should not cause division by zero. The expected average is 0 and the class returned 0. I tested 0 and 100 because they are the accepted range boundaries; both were saved. I also tested -1, 101, NaN, infinity, True, and “abc”. Each raised ValueError and left the grades list empty.')
code('if not isfinite(grade) or grade < 0 or grade > 100:\n    raise ValueError("Grade must be a number from 0 to 100.")')
para('The finiteness check is a specific improvement over only checking below-zero and above-100 values: NaN does not behave like an ordinary number in comparisons. Rejecting it avoids silently recording an unusable grade. A decimal average test used 75.5 and 84.5 and confirmed an average of 80. Display tests checked both the no-grade message and the rounded average.')
heading('5 Integration testing')
para('The main integration path registered Ada Lovelace with ID S-104, entered grade 88, then displayed the same object from the shared list. The test observed one registered student, grades [88.0], and “Average: 88.0”. This checks the connection between the input functions, object, list, calculation, and display—not just each method in isolation. A second test supplied “abc” and 101 before 90; after the small input-message fix described in the debugging section, the program gave a clear message for each invalid entry and saved only 90.0.')
heading('6 System testing')
para('I launched the actual menu program as a subprocess and supplied realistic input sequences. The complete add-grade-display-exit workflow returned process code 0 and printed the expected success messages and average. Other workflows checked a bad menu option, displaying an empty student list, entering an unknown ID, and retrying invalid grade input until 0 was accepted. All four system tests passed.')
heading('7 User acceptance checks')
para('Acceptance story: “As a user, I can register a student, record a grade, and view the correct average without an unexpected error.” The scripted full workflow met this criterion for Ada and grade 88. Additional criteria were that a user receives a useful message for a missing student ID, and can recover from an invalid grade without restarting. The corresponding scripted system tests passed. These checks show that the chosen scenarios work; they do not replace feedback from a real independent user.')
heading('8 Edge cases and error handling')
para('Boundary values 0 and 100 were accepted; -1, 101, NaN, infinity, booleans, and non-numeric text were rejected by the class-level validation. In the interactive workflow, nonnumeric text now prints “Please enter a valid number.” and an out-of-range number prints the range message before the prompt repeats. The empty-list case printed “No students registered.” The missing-ID case printed “Student not found.” A duplicate ID was rejected without adding another student. The menu continued after an invalid option.')
heading('9 Debugging and inspection')
para('While reviewing the saved invalid-grade screenshot, I noticed that entering “abc” displayed Python’s raw conversion error instead of a message written for the user. The program did retry, but the wording was not beginner-friendly. I separated conversion from range checking: text that cannot become a number now prints “Please enter a valid number.” and then repeats the prompt. The integration and system tests now assert this message as well as the 0–100 range message, and all tests passed after the change. The screenshot preserves the pre-fix observation; the updated test output is the post-fix evidence. I used test-based debugging and did not claim an interactive debugger session.')
code('try:\n    grade = float(grade_text)\nexcept ValueError:\n    print("Please enter a valid number.")\n    continue')
heading('10 Performance measurement')
para('The timing script built 10,000 Student objects, then repeated a search for the last ID five times using the program’s simple list scan and calculated the found student’s average. Across the saved runs, the medians were 0.241 ms in the initial log, 0.226 ms in the PyCharm screenshot, 0.225 ms in a post-fix repeat log, and 0.249 ms in the final Task 4 folder run. These are separate real runs, and the variation shows why a small timing sample should not be treated as a precise performance claim. The scan is linear: checking an item near the end requires visiting many list entries. For this small exercise, the measured times are low and I found no evidence that optimization is needed. The result depends on the computer and is not a performance guarantee.')
heading('11 Self code review')
para('I reviewed naming, readability, class responsibilities, duplication, validation, exception handling, and maintainability. The code uses descriptive function names and familiar control flow. Student.add_grade protects the object’s grade list no matter which function calls it. The application functions manage the shared student list and prompts. The simple linear search is easy for a beginner to follow, but it would take longer as the list grows. A future version could use a dictionary keyed by ID after the basic behavior is understood. The project currently loses records at exit; persistence and privacy safeguards would be needed for real use. This was my self-review, not a peer review.')
heading('12 Test case summary')
table = doc.add_table(rows=1, cols=5)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.style = 'Light Shading Accent 1'
headers = ['ID', 'Type', 'Scenario', 'Observed result', 'Status']
for cell, text in zip(table.rows[0].cells, headers):
    cell.text = text
for row in [
    ('UT-001–005','Unit','Object, grade boundaries, average, display','Expected values and messages observed','Pass'),
    ('IT-001–004','Integration','Register → grade → display; retry and missing data','Same object updated; errors handled','Pass'),
    ('ST-001–004','System','Menu workflows and invalid input','Expected output; process exited cleanly','Pass'),
]:
    cells = table.add_row().cells
    for cell, text in zip(cells, row): cell.text = text
for row in table.rows:
    for cell in row.cells:
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for p in cell.paragraphs:
            for r in p.runs: r.font.size = Pt(9)
para('The detailed case list, inputs, expected results, actual results, and statuses are in test_cases/test_cases.csv. The post-fix run executed 13 tests and ended with “OK”. The console output is preserved in evidence/test_run.txt. PyCharm screenshots show the individual 5 unit, 4 integration, and 4 system checks; the unit screenshot contains a grouped result-header count that differs from the raw five-test output for that file. The full discovery run is the count used for the total of 13.')
heading('13 Evidence and limitations')
para('These images were captured from the live PyCharm project and actual program runs. The invalid-grade screenshot records the real behavior before the nonnumeric message was improved; the post-fix test output is recorded separately.')
evidence = [
    ('01_project_structure.png', 'Figure 1. Task 4 project structure and application code.'),
    ('02_unit_test_results.png', 'Figure 2. Unit test source and PyCharm output; raw output reports five tests in this file.'),
    ('02_integration_test_results.png', 'Figure 3. Four integration checks passed in PyCharm.'),
    ('02_system_test_results.png', 'Figure 4. Four full-program system checks passed in PyCharm.'),
    ('03_system_workflow.png', 'Figure 5. Live workflow: register a student, add grade 88, and display average 88.0.'),
    ('04_invalid_grade_retry.png', 'Figure 6. Pre-fix observation: nonnumeric text showed Python conversion wording; 101 was rejected and 90 accepted.'),
    ('05_performance_check.png', 'Figure 7. A separate 10,000-record timing run with a 0.226 ms median.'),
]
for i, (filename, caption) in enumerate(evidence):
    image_path = ROOT / 'evidence' / 'screenshots' / filename
    if image_path.exists():
        picture = doc.add_picture(str(image_path), width=Inches(6.35))
        picture_paragraph = doc.paragraphs[-1]
        picture_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        picture_paragraph.paragraph_format.keep_with_next = True
        cap = doc.add_paragraph(caption)
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.keep_together = True
        for run in cap.runs:
            run.italic = True
            run.font.size = Pt(9)
        if i % 2 == 1 and i < len(evidence) - 1:
            doc.add_page_break()
heading('14 Improvements and future work')
bullets(['Keep records in a file so they remain after the program closes.', 'Add a small user acceptance session with a real user and record their feedback separately.', 'Consider dictionary lookup if measurements on a larger dataset show list scans are too slow.', 'Add automated checks for empty names, IDs, and course values, along with more menu input cases.', 'For any real student-data use, add access control and appropriate privacy protections.'])
heading('15 Conclusion')
para('The actual test run passed all 13 checks across unit, integration, and system levels. The tests provide concrete evidence that the Student object calculates averages, the app validates grades, and the menu connects registration through display. The boundary checks also led me to explain why NaN needs an explicit finiteness test. My timing sample did not show a practical bottleneck for this exercise, while the list-scan design remains a clear future scaling limit. This project demonstrates tested beginner-level behavior; it does not establish readiness for deployment with real student records.')

footer = sec.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
footer.add_run('YuvaIntern Task 4 | Testing and Quality Assurance')
doc.save(OUT)
print(OUT)
