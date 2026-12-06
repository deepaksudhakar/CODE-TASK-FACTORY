# Code Task Factory – Automated Coding Task Generation and Evaluation Platform

## Overview

Code Task Factory is a coding platform designed to generate programming tasks and evaluate submitted solutions using predefined test cases.

The platform combines a Python-based web interface with a C programming backend to provide an interactive coding and evaluation experience.

## Problem Statement

Learning programming requires continuous practice and effective evaluation. Finding suitable coding problems and checking solutions manually can be time-consuming.

Code Task Factory aims to simplify this process by organizing coding tasks, accepting program submissions, and evaluating solutions against test cases.

## Key Features

- Coding task management.
- Programming problem presentation.
- Multiple difficulty levels.
- C-based backend processing.
- Automated test-case evaluation.
- Expected output and actual output comparison.
- Evaluation results and accuracy reporting.
- Python-based user interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| C | Backend processing and evaluation |
| Python | Application interface |
| Streamlit | Web interface |
| Git and GitHub | Version control and project hosting |

## Project Structure

```text
CODE-TASK-FACTORY/
│
├── app.py
├── main.c
├── tasks.txt
├── .gitignore
└── README.md
```

## How It Works

1. The user opens the Code Task Factory application.
2. A coding task is selected.
3. The user writes and submits a solution.
4. The backend processes the submitted program.
5. Test cases are executed.
6. Actual outputs are compared with expected outputs.
7. The platform displays evaluation results.

## Installation

### Prerequisites

- Python
- GCC compiler
- Required Python packages

### Install dependencies

```bash
pip install streamlit
```

### Compile the C backend

```bash
gcc main.c -o CodeTaskFactory.exe
```

### Run the application

```bash
streamlit run app.py
```

## Future Enhancements

- AI-powered coding task generation.
- Support for multiple programming languages.
- More comprehensive test-case generation.
- Performance and execution-time analysis.
- User progress tracking.
- Difficulty-based personalized challenges.

## Project Goal

To make programming practice more accessible through automated task management and solution evaluation.

**Project:** Code Task Factory  
**Category:** Software Development / Educational Technology
