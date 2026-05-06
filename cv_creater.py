"""
========================================================
  CV (Resume) Creator - Python CLI Program
  Uses: reportlab for PDF generation, json for saving data
========================================================
  Installation:
    pip install reportlab

  Run:
    python cv_creator.py
========================================================
"""

import json
import os
import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER

# ── File where user data is saved ──────────────────────────────────────────────
SAVE_FILE = "cv_data.json"


# ══════════════════════════════════════════════════════════════════════════════
#  INPUT HELPERS
# ══════════════════════════════════════════════════════════════════════════════

def prompt(label: str, required: bool = True) -> str:
    """Ask the user for a single line of text. Re-prompts if required and empty."""
    while True:
        value = input(f"  {label}: ").strip()
        if value:
            return value
        if not required:
            return ""
        print(f"    [!] '{label}' is required. Please enter a value.")


def validate_email(email: str) -> bool:
    """Basic e-mail format check."""
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email))


def validate_phone(phone: str) -> bool:
    """Accept digits, spaces, +, -, ( ) — at least 7 characters."""
    return bool(re.match(r"^[\d\s+\-()\[\]]{7,}$", phone))


def get_email() -> str:
    while True:
        email = prompt("Email")
        if validate_email(email):
            return email
        print("    [!] Invalid email format. Example: john@example.com")


def get_phone() -> str:
    while True:
        phone = prompt("Phone Number")
        if validate_phone(phone):
            return phone
        print("    [!] Invalid phone number. Use digits, spaces, +, or -.")


def collect_education() -> list:
    """Collect one or more education entries."""
    entries = []
    print("\n  [Education] Enter details. Type 'done' as Degree to finish.\n")
    while True:
        degree = prompt("  Degree / Qualification ('done' to finish)")
        if degree.lower() == "done":
            break
        institution = prompt("  Institution Name")
        year       = prompt("  Year of Graduation (e.g. 2022 or 2020-2024)")
        gpa        = prompt("  GPA / Grade (optional)", required=False)
        entries.append({
            "degree":      degree,
            "institution": institution,
            "year":        year,
            "gpa":         gpa,
        })
        print()
    return entries


def collect_experience() -> list:
    """Collect one or more work-experience entries."""
    entries = []
    print("\n  [Work Experience] Enter details. Type 'done' as Job Title to finish.\n")
    while True:
        title   = prompt("  Job Title ('done' to finish)")
        if title.lower() == "done":
            break
        company     = prompt("  Company Name")
        duration    = prompt("  Duration (e.g. Jan 2021 – Dec 2023)")
        description = prompt("  Key Responsibilities / Achievements")
        entries.append({
            "title":       title,
            "company":     company,
            "duration":    duration,
            "description": description,
        })
        print()
    return entries


def collect_projects() -> list:
    """Collect optional project entries."""
    entries = []
    print("\n  [Projects] Optional. Type 'done' as Project Name to skip/finish.\n")
    while True:
        name = prompt("  Project Name ('done' to skip/finish)")
        if name.lower() == "done":
            break
        description = prompt("  Short Description")
        tech        = prompt("  Technologies Used (optional)", required=False)
        entries.append({"name": name, "description": description, "tech": tech})
        print()
    return entries


def collect_certifications() -> list:
    """Collect optional certification entries."""
    entries = []
    print("\n  [Certifications] Optional. Type 'done' as Name to skip/finish.\n")
    while True:
        name   = prompt("  Certification Name ('done' to skip/finish)")
        if name.lower() == "done":
            break
        issuer = prompt("  Issuing Organisation (optional)", required=False)
        year   = prompt("  Year (optional)", required=False)
        entries.append({"name": name, "issuer": issuer, "year": year})
        print()
    return entries


# ══════════════════════════════════════════════════════════════════════════════
#  GATHER ALL USER INPUT
# ══════════════════════════════════════════════════════════════════════════════

def gather_cv_data() -> dict:
    """Walk the user through every CV section and return a single dict."""
    print("\n" + "=" * 56)
    print("          CV / RESUME CREATOR — Data Entry")
    print("=" * 56)

    # ── Personal Details ───────────────────────────────────────
    print("\n[1] Personal Details\n")
    name    = prompt("Full Name")
    email   = get_email()
    phone   = get_phone()
    address = prompt("Address (City, Country)")
    linkedin = prompt("LinkedIn URL (optional)", required=False)

    # ── Profile Summary ────────────────────────────────────────
    print("\n[2] Profile Summary\n")
    summary = prompt("Write a short professional summary (2-4 sentences)")

    # ── Education ──────────────────────────────────────────────
    print("\n[3] Education")
    education = collect_education()

    # ── Skills ─────────────────────────────────────────────────
    print("\n[4] Skills\n")
    skills_raw = prompt("Enter skills separated by commas (e.g. Python, SQL, Excel)")
    skills = [s.strip() for s in skills_raw.split(",") if s.strip()]

    # ── Work Experience ────────────────────────────────────────
    print("\n[5] Work Experience")
    experience = collect_experience()

    # ── Projects ───────────────────────────────────────────────
    print("\n[6] Projects")
    projects = collect_projects()

    # ── Certifications ─────────────────────────────────────────
    print("\n[7] Certifications")
    certifications = collect_certifications()

    return {
        "name":           name,
        "email":          email,
        "phone":          phone,
        "address":        address,
        "linkedin":       linkedin,
        "summary":        summary,
        "education":      education,
        "skills":         skills,
        "experience":     experience,
        "projects":       projects,
        "certifications": certifications,
    }


# ══════════════════════════════════════════════════════════════════════════════
#  JSON SAVE / LOAD
# ══════════════════════════════════════════════════════════════════════════════

def save_to_json(data: dict, filepath: str = SAVE_FILE) -> None:
    """Serialise the CV dict to a JSON file."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"\n  [✓] Data saved to '{filepath}'")


def load_from_json(filepath: str = SAVE_FILE) -> dict | None:
    """Load a previously saved CV dict, or return None if not found."""
    if not os.path.exists(filepath):
        return None
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def edit_field(data: dict) -> dict:
    """Simple editor — let the user update a top-level text field."""
    print("\n  Which field would you like to edit?")
    text_fields = ["name", "email", "phone", "address", "linkedin", "summary"]
    for i, f in enumerate(text_fields, 1):
        print(f"    {i}. {f.capitalize():10s}  →  {data.get(f, '')}")
    print("    0. Cancel")
    choice = input("  Enter number: ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(text_fields):
        field = text_fields[int(choice) - 1]
        data[field] = prompt(f"New value for '{field}'")
        print(f"  [✓] '{field}' updated.")
    return data


# ══════════════════════════════════════════════════════════════════════════════
#  PDF GENERATION
# ══════════════════════════════════════════════════════════════════════════════

# Colour palette (ATS-friendly: mostly black/dark grey, one accent)
ACCENT   = colors.HexColor("#1a1a2e")   # dark navy for headings
BODY     = colors.HexColor("#222222")   # near-black body text
SUBTEXT  = colors.HexColor("#555555")   # grey sub-info
DIVIDER  = colors.HexColor("#cccccc")   # light grey rule


def build_styles() -> dict:
    """Create and return all Paragraph styles used in the CV."""
    base = getSampleStyleSheet()

    styles = {
        "name": ParagraphStyle(
            "name",
            fontSize=22,
            leading=26,
            textColor=ACCENT,
            fontName="Helvetica-Bold",
            alignment=TA_LEFT,
            spaceAfter=2,
        ),
        "contact": ParagraphStyle(
            "contact",
            fontSize=9,
            leading=13,
            textColor=SUBTEXT,
            fontName="Helvetica",
            alignment=TA_LEFT,
            spaceAfter=8,
        ),
        "section_heading": ParagraphStyle(
            "section_heading",
            fontSize=11,
            leading=15,
            textColor=ACCENT,
            fontName="Helvetica-Bold",
            spaceBefore=10,
            spaceAfter=3,
            textTransform="uppercase",
        ),
        "body": ParagraphStyle(
            "body",
            fontSize=9.5,
            leading=14,
            textColor=BODY,
            fontName="Helvetica",
            spaceAfter=4,
        ),
        "item_title": ParagraphStyle(
            "item_title",
            fontSize=10,
            leading=14,
            textColor=BODY,
            fontName="Helvetica-Bold",
            spaceAfter=1,
        ),
        "item_sub": ParagraphStyle(
            "item_sub",
            fontSize=9,
            leading=13,
            textColor=SUBTEXT,
            fontName="Helvetica-Oblique",
            spaceAfter=3,
        ),
        "skill_badge": ParagraphStyle(
            "skill_badge",
            fontSize=9.5,
            leading=14,
            textColor=BODY,
            fontName="Helvetica",
        ),
    }
    return styles


def divider() -> HRFlowable:
    """Thin horizontal rule used below section headings."""
    return HRFlowable(
        width="100%", thickness=0.6, color=DIVIDER,
        spaceAfter=4, spaceBefore=0
    )


def section_heading(title: str, styles: dict):
    """Return heading paragraph + divider as a list."""
    return [Paragraph(title, styles["section_heading"]), divider()]


def build_pdf(data: dict, output_path: str) -> None:
    """Assemble all CV sections and write the PDF to *output_path*."""

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
    )

    styles = build_styles()
    story  = []   # list of Flowable objects

    # ── HEADER ────────────────────────────────────────────────
    story.append(Paragraph(data["name"], styles["name"]))

    contact_parts = [data["email"], data["phone"], data["address"]]
    if data.get("linkedin"):
        contact_parts.append(data["linkedin"])
    story.append(Paragraph("  |  ".join(contact_parts), styles["contact"]))
    story.append(HRFlowable(width="100%", thickness=1.2, color=ACCENT, spaceAfter=6))

    # ── PROFILE SUMMARY ───────────────────────────────────────
    if data.get("summary"):
        story += section_heading("Profile Summary", styles)
        story.append(Paragraph(data["summary"], styles["body"]))
        story.append(Spacer(1, 4))

    # ── EDUCATION ─────────────────────────────────────────────
    if data.get("education"):
        story += section_heading("Education", styles)
        for edu in data["education"]:
            title = edu["degree"]
            sub   = edu["institution"]
            if edu.get("year"):
                sub += f"  —  {edu['year']}"
            if edu.get("gpa"):
                sub += f"  |  GPA: {edu['gpa']}"
            story.append(Paragraph(title, styles["item_title"]))
            story.append(Paragraph(sub,   styles["item_sub"]))
        story.append(Spacer(1, 4))

    # ── SKILLS ────────────────────────────────────────────────
    if data.get("skills"):
        story += section_heading("Skills", styles)
        # Lay out skills in a simple wrapped paragraph (comma-separated)
        skill_text = "  •  ".join(data["skills"])
        story.append(Paragraph(skill_text, styles["skill_badge"]))
        story.append(Spacer(1, 4))

    # ── WORK EXPERIENCE ───────────────────────────────────────
    if data.get("experience"):
        story += section_heading("Work Experience", styles)
        for exp in data["experience"]:
            # Row: Job Title (bold) on left, Duration on right
            title_para    = Paragraph(exp["title"],    styles["item_title"])
            duration_para = Paragraph(exp["duration"], styles["item_sub"])
            t = Table(
                [[title_para, duration_para]],
                colWidths=["65%", "35%"],
            )
            t.setStyle(TableStyle([
                ("VALIGN",      (0, 0), (-1, -1), "TOP"),
                ("RIGHTPADDING",(1, 0), (1, 0),   0),
                ("LEFTPADDING", (0, 0), (0, 0),   0),
                ("BOTTOMPADDING",(0,0), (-1,-1),  1),
            ]))
            story.append(t)
            story.append(Paragraph(exp["company"], styles["item_sub"]))
            story.append(Paragraph(exp["description"], styles["body"]))
        story.append(Spacer(1, 4))

    # ── PROJECTS ──────────────────────────────────────────────
    if data.get("projects"):
        story += section_heading("Projects", styles)
        for proj in data["projects"]:
            title = proj["name"]
            if proj.get("tech"):
                title += f"  |  {proj['tech']}"
            story.append(Paragraph(title,            styles["item_title"]))
            story.append(Paragraph(proj["description"], styles["body"]))
        story.append(Spacer(1, 4))

    # ── CERTIFICATIONS ────────────────────────────────────────
    if data.get("certifications"):
        story += section_heading("Certifications", styles)
        for cert in data["certifications"]:
            parts = [cert["name"]]
            if cert.get("issuer"):
                parts.append(cert["issuer"])
            if cert.get("year"):
                parts.append(cert["year"])
            story.append(Paragraph("  •  ".join(parts), styles["body"]))
        story.append(Spacer(1, 4))

    # ── BUILD PDF ─────────────────────────────────────────────
    doc.build(story)
    print(f"\n  [✓] CV saved as '{output_path}'")


# ══════════════════════════════════════════════════════════════════════════════
#  MAIN MENU
# ══════════════════════════════════════════════════════════════════════════════

def main():
    print("\n" + "=" * 56)
    print("          CV / RESUME CREATOR")
    print("=" * 56)

    saved = load_from_json()

    if saved:
        print(f"\n  A saved CV was found for: {saved.get('name', 'Unknown')}")
        print("  1. Use saved data (edit if needed)")
        print("  2. Start fresh")
        choice = input("\n  Your choice [1/2]: ").strip()
        if choice == "1":
            data = saved
            print("\n  [Edit mode] Press Enter to keep existing value.")
            if input("  Edit any basic field? (y/n): ").lower() == "y":
                data = edit_field(data)
        else:
            data = gather_cv_data()
    else:
        data = gather_cv_data()

    # ── Save JSON ──────────────────────────────────────────────
    save_to_json(data)

    # ── Generate PDF ───────────────────────────────────────────
    safe_name = re.sub(r"[^\w\s-]", "", data["name"]).strip().replace(" ", "_")
    pdf_name  = f"{safe_name}_CV.pdf"
    build_pdf(data, pdf_name)

    print("\n  All done! Your CV is ready.")
    print(f"  PDF file  : {pdf_name}")
    print(f"  JSON file : {SAVE_FILE}")
    print("=" * 56 + "\n")


if __name__ == "__main__":
    main()
