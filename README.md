# CV Creator

*Python CLI • PDF Generation • ATS-Friendly Resume Builder*

> **Version 1.0** • Python 3.10+ • MIT License

---

> ⚡ **Quick Start:** `pip install reportlab` then `python cv_creator.py`

> 📄 **Output:** A professional PDF CV + `cv_data.json` saved to your working directory

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [Output Files](#output-files)
- [Reloading & Editing Saved Data](#reloading--editing-saved-data)
- [Input Validation](#input-validation)
- [Project Structure](#project-structure)
- [Customisation](#customisation)
- [Troubleshooting](#troubleshooting)
- [License](#license)

---

## Overview

CV Creator is a beginner-friendly Python command-line program that guides you step-by-step through entering your resume details and instantly produces a clean, professional PDF — formatted for ATS (Applicant Tracking System) compatibility with no images or graphics, just well-structured text.

Your data is also saved to a JSON file so you can reload, edit, and regenerate your CV at any time without re-entering everything from scratch.

---

## Features

### Core Features

- Interactive CLI — step-by-step prompts for every CV section
- Multiple entries — add as many education and experience items as you like
- Optional sections — Projects and Certifications can be skipped
- Input validation — email format, phone number format, required field checks
- Professional PDF output using the ReportLab library
- ATS-friendly layout — no graphics, clean structured text

### Save & Reload

- Auto-saves all data to `cv_data.json` after each run
- On next launch, detects saved data and offers to reuse it
- Built-in field editor — update any personal detail without re-entering everything

---

## Requirements

| Requirement | Details |
|---|---|
| Python | 3.10 or higher |
| Library | `reportlab` (the only external dependency) |

---

## Installation

```bash
pip install reportlab
```

That's it. No other packages are needed.

---

## How to Run

```bash
python cv_creator.py
```

The program will walk you through **7 sections**:

| # | Section | What You Enter |
|---|---|---|
| 1 | Personal Details | Full name, email, phone, address, LinkedIn URL (optional) |
| 2 | Profile Summary | 2–4 sentence professional bio |
| 3 | Education | Degree, institution, year, GPA — repeat for each qualification |
| 4 | Skills | Comma-separated list, e.g. `Python, SQL, Docker` |
| 5 | Work Experience | Job title, company, duration, responsibilities — repeat for each role |
| 6 | Projects | Project name, description, tech stack *(optional)* |
| 7 | Certifications | Cert name, issuer, year *(optional)* |

> **Tip:** For sections with multiple entries, type `done` when prompted for the first field to finish that section.

---

## Output Files

### 📄 PDF Resume

**File name:** `YourName_CV.pdf`

The PDF uses a clean layout with dark navy headings and clear section dividers. Sections appear in this order:

1. Header — Name + contact details
2. Profile Summary
3. Education
4. Skills — dot-separated inline list
5. Work Experience — title + duration, company, description
6. Projects *(if entered)*
7. Certifications *(if entered)*

### 💾 JSON Data File

**File name:** `cv_data.json`

Stores all your CV data for reloading on the next run. You can also open and edit it manually in any text editor.

---

## Reloading & Editing Saved Data

When you run the program a second time, it detects your saved `cv_data.json` automatically:

```
A saved CV was found for: Aisha Rahman
  1. Use saved data (edit if needed)
  2. Start fresh

Your choice [1/2]: 1
```

- Choose `1` to reuse saved data and optionally update any basic field
- Choose `2` to start a completely fresh data-entry session

---

## Input Validation

| Field | Validation Rule |
|---|---|
| Email | Must match standard format: `user@domain.tld` |
| Phone | Digits, spaces, `+`, `-`, `( )` allowed; minimum 7 characters |
| Required fields | Re-prompts until a non-empty value is entered |
| Optional fields | Press `Enter` to leave blank and skip |

---

## Project Structure

```
cv_creator.py       ←  Main program (single file)
cv_data.json        ←  Auto-generated after first run
YourName_CV.pdf     ←  Generated PDF resume
```

---

## Customisation

All styling lives in the `build_styles()` function inside `cv_creator.py`:

| What to Change | Where |
|---|---|
| Accent colour | `ACCENT = HexColor("#1a1a2e")` — swap any hex value |
| Font size | `fontSize` in each `ParagraphStyle` |
| Page margins | `leftMargin` / `rightMargin` / `topMargin` / `bottomMargin` in `build_pdf()` |
| Section order | Reorder blocks inside `build_pdf()` |

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError: reportlab` | Run `pip install reportlab` |
| PDF not opening | Ensure a PDF viewer is installed; try renaming the file |
| Special characters appear wrong | Use Python 3.10+; file is saved as UTF-8 |
| JSON file not found on reload | Run the program once first to generate `cv_data.json` |

---

## License

This project is released under the **MIT License**. You are free to use, copy, modify, and distribute it for personal or commercial purposes.

Contributions and improvements are welcome.

---

*CV Creator • Built with Python & ReportLab • ATS-Friendly*
