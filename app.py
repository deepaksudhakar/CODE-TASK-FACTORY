
import streamlit as st
import subprocess
import os
import re
import tempfile
from datetime import datetime

st.set_page_config(
    page_title="Code Task Factory",
    page_icon="⚙️",
    layout="wide"
)

# ---------------- TASK DATABASE ----------------

tasks = {
    1: {
        "title": "Find Largest Element",
        "topic": "Arrays",
        "difficulty": "Beginner",
        "description": "Find the largest number in an array.",
        "tests": [
            ("5 10 20 5 40 30", "40"),
            ("4 -5 -2 -9 -1", "-1"),
            ("3 100 200 50", "200"),
            ("1 75", "75")
        ]
    },

    2: {
        "title": "Reverse an Array",
        "topic": "Arrays",
        "difficulty": "Beginner",
        "description": "Reverse the elements of an array.",
        "tests": [
            ("5 1 2 3 4 5", "5 4 3 2 1"),
            ("4 10 20 30 40", "40 30 20 10"),
            ("3 7 8 9", "9 8 7")
        ]
    },

    3: {
        "title": "Find Second Largest",
        "topic": "Arrays",
        "difficulty": "Intermediate",
        "description": "Find the second largest distinct element.",
        "tests": [
            ("5 10 20 30 40 50", "40"),
            ("4 5 8 2 9", "8"),
            ("5 10 10 8 7 6", "8")
        ]
    },

    4: {
        "title": "Check Palindrome",
        "topic": "Strings",
        "difficulty": "Beginner",
        "description": "Check whether the given word is a palindrome.",
        "tests": [
            ("madam", "Palindrome"),
            ("hello", "Not Palindrome"),
            ("level", "Palindrome")
        ]
    },

    5: {
        "title": "Count Vowels",
        "topic": "Strings",
        "difficulty": "Beginner",
        "description": "Count the vowels in a given word.",
        "tests": [
            ("education", "5"),
            ("hello", "2"),
            ("sky", "0")
        ]
    },

    6: {
        "title": "Factorial",
        "topic": "Loops",
        "difficulty": "Beginner",
        "description": "Calculate the factorial of a number.",
        "tests": [
            ("5", "120"),
            ("4", "24"),
            ("0", "1")
        ]
    },

    7: {
        "title": "Prime Number",
        "topic": "Loops",
        "difficulty": "Intermediate",
        "description": "Check whether a number is prime.",
        "tests": [
            ("17", "Prime"),
            ("10", "Not Prime"),
            ("2", "Prime")
        ]
    },

    8: {
        "title": "Fibonacci Series",
        "topic": "Loops",
        "difficulty": "Intermediate",
        "description": "Generate the Fibonacci series.",
        "tests": [
            ("7", "0 1 1 2 3 5 8"),
            ("5", "0 1 1 2 3"),
            ("1", "0")
        ]
    }
}

# ---------------- SESSION STORAGE ----------------

if "history" not in st.session_state:
    st.session_state.history = []

if "selected_task" not in st.session_state:
    st.session_state.selected_task = 1

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #101522;
}
h1, h2, h3 {
    color: #64D9FF;
}
div[data-testid="stMetric"] {
    background-color: #1D293B;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("⚙️ CODE TASK FACTORY")
st.caption("Learn. Code. Test. Improve.")

# ---------------- NAVIGATION ----------------

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Task Factory",
        "Coding Workspace",
        "Submission History",
        "About"
    ]
)

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.header("Your Coding Dashboard")

    a, b, c = st.columns(3)

    a.metric("Available Tasks", len(tasks))
    b.metric("Programming Topics", 3)
    c.metric("Total Submissions", len(st.session_state.history))

    accepted = sum(
        1 for item in st.session_state.history
        if item["verdict"] == "Accepted"
    )

    st.metric("Accepted Submissions", accepted)

    st.info(
        "Welcome to Code Task Factory! "
        "Choose a challenge and improve your coding skills."
    )

# ---------------- TASK FACTORY ----------------

elif page == "Task Factory":

    st.header("🚀 Task Factory")

    topic = st.selectbox(
        "Select Topic",
        ["All", "Arrays", "Strings", "Loops"]
    )

    difficulty = st.selectbox(
        "Select Difficulty",
        ["All", "Beginner", "Intermediate", "Advanced"]
    )

    for task_id, task in tasks.items():

        if topic != "All" and task["topic"] != topic:
            continue

        if difficulty != "All" and task["difficulty"] != difficulty:
            continue

        with st.container(border=True):

            st.subheader(task["title"])

            st.write("Topic:", task["topic"])
            st.write("Difficulty:", task["difficulty"])
            st.write(task["description"])

            if st.button(
                "Open Coding Workspace",
                key=f"open_{task_id}"
            ):

                st.session_state.selected_task = task_id
                st.session_state.page = "Coding Workspace"
                st.rerun()

# ---------------- CODING WORKSPACE ----------------

elif page == "Coding Workspace":

    st.header("💻 Coding Workspace")

    task_ids = list(tasks.keys())

    selected = st.selectbox(
        "Choose Challenge",
        task_ids,
        format_func=lambda x: tasks[x]["title"],
        index=task_ids.index(st.session_state.selected_task)
    )

    st.session_state.selected_task = selected

    task = tasks[selected]

    st.subheader(task["title"])

    st.write(task["description"])

    col1, col2 = st.columns(2)

    col1.write("**Topic:** " + task["topic"])
    col2.write("**Difficulty:** " + task["difficulty"])

    st.divider()

    st.subheader("Sample Test Case")

    st.write("Input")
    st.code(task["tests"][0][0])

    st.write("Expected Output")
    st.code(task["tests"][0][1])

    st.caption(
        f"This challenge contains {len(task['tests'])} test cases."
    )

    st.divider()

    st.subheader("Write Your C Program")

    default_code = """#include <stdio.h>

int main() {

    // Write your solution here

    return 0;
}
"""

    code = st.text_area(
        "C Code Editor",
        value=default_code,
        height=350,
        key="code_editor"
    )

    st.warning(
        "Prototype runner: execute only trusted code written by you. "
        "Timeouts are not a security sandbox."
    )

    if st.button("🚀 Submit & Evaluate", type="primary"):

        if not code.strip():
            st.error("Please enter your C program.")

        elif len(code) > 20000:
            st.error("Code is too large.")

        else:

            passed = 0
            failed = 0
            results = []

            with st.spinner("Compiling your program..."):

                with tempfile.TemporaryDirectory() as temp_dir:

                    source = os.path.join(temp_dir, "solution.c")
                    executable = os.path.join(
                        temp_dir, "solution.exe"
                    )

                    with open(
                        source, "w", encoding="utf-8"
                    ) as file:
                        file.write(code)

                    try:

                        compilation = subprocess.run(
                            ["gcc", source, "-o", executable],
                            capture_output=True,
                            text=True,
                            timeout=10
                        )

                        if compilation.returncode != 0:

                            st.error("Compilation Error")
                            st.code(compilation.stderr)

                        else:

                            st.success("Compilation Successful!")

                            for index, test in enumerate(
                                task["tests"], start=1
                            ):

                                test_input, expected = test

                                try:

                                    execution = subprocess.run(
                                        [executable],
                                        input=test_input,
                                        capture_output=True,
                                        text=True,
                                        timeout=3
                                    )

                                    actual = execution.stdout.strip()

                                    if execution.returncode != 0:

                                        status = "Runtime Error"
                                        failed += 1

                                    elif actual.split() == expected.split():

                                        status = "Passed"
                                        passed += 1

                                    else:

                                        status = "Failed"
                                        failed += 1

                                    results.append({
                                        "number": index,
                                        "input": test_input,
                                        "expected": expected,
                                        "actual": actual,
                                        "status": status,
                                        "error": execution.stderr
                                    })

                                except subprocess.TimeoutExpired:

                                    failed += 1

                                    results.append({
                                        "number": index,
                                        "input": test_input,
                                        "expected": expected,
                                        "actual": "Time Limit Exceeded",
                                        "status": "Time Limit Exceeded",
                                        "error": ""
                                    })

                                except Exception as error:

                                    failed += 1

                                    results.append({
                                        "number": index,
                                        "input": test_input,
                                        "expected": expected,
                                        "actual": str(error),
                                        "status": "Execution Error",
                                        "error": ""
                                    })

                            total = len(task["tests"])
                            accuracy = (passed / total) * 100

                            if passed == total:
                                verdict = "Accepted"
                            elif passed > 0:
                                verdict = "Partially Accepted"
                            else:
                                verdict = "Wrong Answer"

                            st.session_state.history.append({
                                "task": task["title"],
                                "passed": passed,
                                "failed": failed,
                                "accuracy": accuracy,
                                "verdict": verdict,
                                "time": datetime.now().strftime(
                                    "%d-%m-%Y %H:%M:%S"
                                )
                            })

                            st.divider()

                            st.header("📊 Evaluation Results")

                            a, b, c = st.columns(3)

                            a.metric("Passed", passed)
                            b.metric("Failed", failed)
                            c.metric(
                                "Accuracy",
                                f"{accuracy:.1f}%"
                            )

                            if verdict == "Accepted":
                                st.success("🎉 Final Status: Accepted")

                            elif verdict == "Partially Accepted":
                                st.warning(
                                    "Final Status: Partially Accepted"
                                )

                            else:
                                st.error("Final Status: Wrong Answer")

                            st.subheader("Test Case Details")

                            for result in results:

                                with st.expander(
                                    f"Test Case {result['number']} - "
                                    f"{result['status']}"
                                ):

                                    st.write("Input")
                                    st.code(result["input"])

                                    st.write("Expected Output")
                                    st.code(result["expected"])

                                    st.write("Actual Output")
                                    st.code(
                                        result["actual"] or "(No output)"
                                    )

                                    if result["error"]:
                                        st.write("Error Details")
                                        st.code(result["error"])

                    except subprocess.TimeoutExpired:

                        st.error("Compilation timed out.")

                    except Exception as error:

                        st.error(f"System Error: {error}")

# ---------------- SUBMISSION HISTORY ----------------

elif page == "Submission History":

    st.header("📜 Submission History")

    if not st.session_state.history:

        st.info("No submissions yet. Solve a challenge first!")

    else:

        for index, item in enumerate(
            reversed(st.session_state.history), start=1
        ):

            with st.container(border=True):

                st.subheader(item["task"])

                a, b, c = st.columns(3)

                a.metric("Passed", item["passed"])
                b.metric("Failed", item["failed"])
                c.metric("Accuracy", f"{item['accuracy']:.1f}%")

                st.write("Verdict:", item["verdict"])
                st.caption("Submitted: " + item["time"])

# ---------------- ABOUT ----------------

elif page == "About":

    st.header("About Code Task Factory")

    st.write("""
    Code Task Factory is an interactive programming
    challenge and evaluation platform.

    Technologies:
    - C Programming: Task management foundation
    - Python: Backend integration and evaluation
    - Streamlit: Web interface
    - GCC: C compilation

    Features:
    - Programming challenges
    - Difficulty filtering
    - Coding workspace
    - Automated test evaluation
    - Submission history
    """)

st.divider()

st.caption(
    "CODE TASK FACTORY | Built with C, Python and Streamlit"
)
