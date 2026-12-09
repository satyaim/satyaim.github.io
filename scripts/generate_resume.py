#!/usr/bin/env python3
"""Generate the printable two-page resume PDF using only the Python standard library."""

from pathlib import Path
import textwrap


OUTPUT = Path(__file__).resolve().parents[1] / "pdf" / "Satyavrat_Sharma_Resume_2026.pdf"
PAGE_WIDTH, PAGE_HEIGHT = 595, 842
INK = (35, 48, 42)
BODY = (69, 82, 74)
MUTED = (99, 113, 103)
ACCENT = (86, 118, 64)
RULE = (213, 221, 211)


def pdf_text(value):
    return (
        value.replace("—", "-")
        .replace("–", "-")
        .replace("·", "|")
        .replace("’", "'")
        .replace("“", '"')
        .replace("”", '"')
        .encode("cp1252", "replace")
        .decode("cp1252")
    )


class Page:
    def __init__(self, number):
        self.number = number
        self.ops = []
        self.links = []
        self.y = 0

    def text(self, x, top, value, size=9, font="F1", color=BODY, link=None):
        value = pdf_text(value)
        safe = value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        rgb = " ".join(f"{channel / 255:.3f}" for channel in color)
        baseline = PAGE_HEIGHT - top - size
        self.ops.append(
            f"{rgb} rg BT /{font} {size} Tf 1 0 0 1 {x:.1f} {baseline:.1f} Tm ({safe}) Tj ET"
        )
        width = len(value) * size * 0.51
        if link:
            self.links.append(
                (x - 1, top - 1, x + width + 1, top + size + 2, link)
            )
        return width

    def line(self, top, start=44, end=551, color=RULE, width=0.7):
        rgb = " ".join(f"{channel / 255:.3f}" for channel in color)
        y = PAGE_HEIGHT - top
        self.ops.append(f"{rgb} RG {width} w {start} {y:.1f} m {end} {y:.1f} l S")

    def header(self):
        self.text(44, 34, "Satyavrat Sharma", 26, "F2", INK)
        self.text(45, 65, "Software Engineer II  /  Microsoft", 11, "F2", ACCENT)
        self.text(45, 85, "Bengaluru, India", 8.5, color=MUTED)
        self.text(
            153, 85, "thisissatyavrat@gmail.com", 8.5, color=ACCENT,
            link="mailto:thisissatyavrat@gmail.com",
        )
        self.text(
            315, 85, "linkedin.com/in/satyavrat-sharma", 8.2, color=ACCENT,
            link="https://linkedin.com/in/satyavrat-sharma",
        )
        self.text(
            472, 85, "GitHub", 8.5, color=ACCENT,
            link="https://github.com/satyaim",
        )
        self.line(105, color=ACCENT, width=1.5)
        self.y = 120

    def section(self, title):
        self.text(44, self.y, title.upper(), 9.5, "F2", ACCENT)
        self.line(self.y + 16)
        self.y += 25

    def paragraph(self, value, x=145, width=406, size=9, leading=12.4, bullet=False):
        available = width - (12 if bullet else 0)
        max_chars = max(18, int(available / (size * 0.50)))
        lines = textwrap.wrap(
            pdf_text(value), width=max_chars, break_long_words=False, break_on_hyphens=False
        ) or [""]
        for index, line in enumerate(lines):
            line_x = x + (11 if bullet else 0)
            if bullet and index == 0:
                self.text(x, self.y, "•", size, "F2", ACCENT)
            elif bullet:
                self.text(x + 2, self.y, "–", size, "F1", MUTED)
            self.text(line_x, self.y, line, size, color=BODY)
            self.y += leading

    def job(self, date, title, bullets, note=None):
        start = self.y
        self.text(44, start + 1, date, 7.8, "F2", MUTED)
        self.text(145, start, title, 9.2, "F2", INK)
        self.y += 14
        if note:
            self.paragraph(note, size=9, leading=12)
        for bullet in bullets:
            self.paragraph(bullet, size=8.8, leading=11.4, bullet=True)
        self.y += 8

    def footer(self):
        self.line(802)
        self.text(44, 811, "SATYAVRAT SHARMA  /  RESUME", 7.2, "F2", MUTED)
        self.text(510, 811, f"{self.number:02d} / 02", 7.2, "F2", MUTED)


def build_pages():
    first = Page(1)
    first.header()
    first.section("Profile")
    first.paragraph(
        "Software engineer with 6+ years of experience building AI-powered products, "
        "cloud services, data platforms, and reliable user experiences. Currently developing "
        "agentic experiences for Microsoft partners.",
        x=44,
        width=507,
        size=9.4,
        leading=13,
    )
    first.y += 5
    first.section("Selected impact")
    first.text(44, first.y, "94%", 17, "F2", ACCENT)
    first.text(44, first.y + 21, "incidents auto-mitigated", 7.2, color=MUTED)
    first.text(220, first.y, "70 min", 17, "F2", ACCENT)
    first.text(220, first.y + 21, "median incident mitigation", 7.2, color=MUTED)
    first.text(412, first.y, "350K+", 17, "F2", ACCENT)
    first.text(412, first.y + 21, "partners served by data pipeline", 7.2, color=MUTED)
    first.y += 44
    first.section("Experience")
    first.job(
        "Feb 2024 - Present",
        "Software Engineer II  |  Microsoft",
        [
            "Productionized a multi-channel, multi-turn AI agent for the Partner Center Referrals workspace, supporting A2A and AG-UI with compliance and evaluations.",
            "Helped onboard 21 teams to Azure SRE Agent; 94% of incidents were auto-mitigated and median mitigation time fell from 2.3 days to 70 minutes.",
            "Built RAG-based partner research for 500+ Microsoft users and launched natural-language hybrid search across the Microsoft solution catalog.",
            "Re-architected a data pipeline serving 350K+ partners, cutting processing time from 48+ hours to about 3 hours.",
            "Designed the referrals agent for multi-turn use across chat, UX, and Teams with A2A orchestration, AG-UI, compliance, and evaluations.",
            "Built Hybrid Solution Search with Azure AI Search and vector similarity across the Microsoft solution catalog.",
        ],
        "Building M365 Copilot Chat and Cowork experiences for partner organizations.",
    )
    first.job(
        "Jul 2021 - Feb 2024",
        "Software Engineer I  |  Microsoft",
        [
            "Improved service availability by 30% through safe deployments, health monitoring, and controlled rollouts.",
            "Reduced p95 page load time from 8 seconds to under 1 second using CDN and browser caching, code splitting, and lazy loading.",
            "Migrated UX and API services to Azure Front Door; raised data pipeline success rates above 95% with data-quality checks.",
            "Revamped partner business profile creation for Microsoft Marketplace and AppSource listings.",
        ],
    )

    if first.y > 780:
        raise ValueError(f"Page 1 content exceeds safe area: {first.y:.1f}pt")

    second = Page(2)
    second.header()
    second.section("Earlier experience")
    second.job(
        "Jan 2021 - Jun 2021",
        "Software Engineer Intern  |  Zeotap",
        ["Built first-party web activity collection, integrated 10+ partners, and scaled tracking APIs on Google Kubernetes Engine."],
    )
    second.job(
        "May 2020 - Jul 2020",
        "Software Engineer Intern  |  Microsoft",
        ["Developed a metadata-driven sales planning dashboard with visual analytics for revenue estimates and forecasts."],
    )
    second.job(
        "May 2018 - Jul 2018",
        "Summer Intern  |  Myra Medicines",
        ["Analyzed customer and order data to understand purchasing behavior, user segments, and market baskets."],
    )

    second.section("Selected projects")
    projects = [
        (
            "Tennis Coach AI",
            "gentle-water-07018a50f.2.azurestaticapps.net",
            "https://gentle-water-07018a50f.2.azurestaticapps.net/",
            "AI tennis coaching cues from video using ball tracking, posture recognition, and LLM analysis.",
        ),
        (
            "Personal Stock Screener",
            "wonderful-flower-011450400.4.azurestaticapps.net",
            "https://wonderful-flower-011450400.4.azurestaticapps.net/",
            "Stock and index screening, sector rotation analysis, and AI insights built on open data.",
        ),
        (
            "Slow Roads",
            "kind-grass-0285a2200.7.azurestaticapps.net",
            "https://kind-grass-0285a2200.7.azurestaticapps.net/",
            "Hardware-accelerated browser game built with open-source resources.",
        ),
    ]
    for title, url, target, description in projects:
        second.text(44, second.y, title, 9.2, "F2", INK, target)
        second.text(310, second.y + 1, url, 7.3, color=ACCENT)
        second.paragraph(description, x=44, width=507, size=8.9, leading=12)
        second.y += 6

    second.section("Technical skills")
    for label, skills in [
        ("AI", "A2A, AG-UI, RAG, MCP, Copilot"),
        ("Frontend", "React.js, TypeScript"),
        ("Backend", "C#, Node.js, .NET Core"),
        ("Data pipelines", "Azure Databricks, Scala"),
        ("Cloud & other", "Azure, GCP, Azure AI Search, Git, performance, network security"),
    ]:
        second.text(44, second.y, label, 8.3, "F2", INK)
        second.text(145, second.y, skills, 8.3, color=BODY)
        second.y += 13
    second.y += 8

    second.section("Education")
    second.text(44, second.y, "2016 - 2021", 7.8, "F2", MUTED)
    second.text(145, second.y, "B.E. Computer Science & M.Sc. Mathematics  |  BITS Pilani", 9, "F2", INK)
    second.y += 13
    second.text(145, second.y, "Grade: 8.2 / 10 in both programs", 8.4)
    second.y += 17
    second.text(44, second.y, "2014 - 2016", 7.8, "F2", MUTED)
    second.text(145, second.y, "Senior Secondary  |  Hans Raj Model School", 9, "F2", INK)
    second.y += 13
    second.text(145, second.y, "94.8%", 8.4)
    second.y += 17

    second.section("Recognition")
    awards = [
        ("Quality & Security Stars Award  |  2026", "Automated incident triage; SRE Agent autonomously mitigated 87% of 100+ incidents.", None),
        ("Quality & Security Stars Award  |  2025", "Raised lead conversion 200%, cut clicks 98%, and reduced task time from 10 minutes to 1.", None),
        ("Microsoft Global Hackathon  |  2024", "2nd place, AI Transformation for Azure Experiences & Ecosystems.", "https://www.credly.com/badges/a1534876-0394-4a8d-be60-abf476bb001a"),
        ("Microsoft Global Hackathon  |  2022", "3rd place, Employee Experience 360 topic challenge.", "https://www.credly.com/badges/2372a6b2-7c32-4047-8a33-5b6ce1360754"),
    ]
    for title, description, url in awards:
        second.text(44, second.y, title, 8.5, "F2", INK, url)
        second.y += 11
        second.paragraph(description, x=44, width=507, size=8.7, leading=11.2)
        second.y += 5

    second.section("Leadership")
    second.text(44, second.y, "Apr 2018 - Apr 2019", 7.8, "F2", MUTED)
    second.text(145, second.y, "Web Development Mentor  |  Coding Club, BITS Pilani", 8.7, "F2", INK)
    second.y += 12
    second.paragraph(
        "Mentored the team building the college sports festival website and registration software.",
        x=145,
        width=406,
        size=8.4,
        leading=10,
    )
    second.y += 4

    second.section("Certifications")
    second.text(44, second.y, "Coursera", 7.8, "F2", MUTED)
    second.text(145, second.y, "Neural Networks and Deep Learning", 8.6, "F2", INK)
    second.y += 11
    second.text(145, second.y, "Improving Deep Neural Networks: Hyperparameter Tuning, Regularization and Optimization", 7.9)
    second.y += 12

    if second.y > 780:
        raise ValueError(f"Page 2 content exceeds safe area: {second.y:.1f}pt")
    first.footer()
    second.footer()
    return [first, second]


def create_pdf(pages):
    objects = {}
    page_ids = [5 + number * 2 for number in range(len(pages))]
    content_ids = [page_id + 1 for page_id in page_ids]
    annotation_ids_by_page = []
    next_annotation_id = 10
    for page in pages:
        page_annotation_ids = list(range(next_annotation_id, next_annotation_id + len(page.links)))
        annotation_ids_by_page.append(page_annotation_ids)
        next_annotation_id += len(page_annotation_ids)
    objects[1] = b"<< /Type /Catalog /Pages 2 0 R >>"
    objects[2] = (
        f"<< /Type /Pages /Kids [{' '.join(f'{item} 0 R' for item in page_ids)}] "
        f"/Count {len(page_ids)} >>"
    ).encode()
    objects[3] = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"
    objects[4] = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>"
    for page_id, content_id, page, annotation_ids in zip(
        page_ids, content_ids, pages, annotation_ids_by_page
    ):
        content = "\n".join(page.ops).encode("cp1252", "replace")
        objects[page_id] = (
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PAGE_WIDTH} {PAGE_HEIGHT}] "
            f"/Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {content_id} 0 R "
            f"/Annots [{' '.join(f'{item} 0 R' for item in annotation_ids)}] >>"
        ).encode()
        objects[content_id] = (
            f"<< /Length {len(content)} >>\nstream\n".encode()
            + content
            + b"\nendstream"
        )
    info_id = 9
    objects[info_id] = (
        b"<< /Title (Satyavrat Sharma - Resume) /Author (Satyavrat Sharma) "
        b"/Subject (Software Engineer Resume) >>"
    )
    for page, page_annotation_ids in zip(pages, annotation_ids_by_page):
        for (x1, top1, x2, top2, target), annotation_id in zip(
            page.links, page_annotation_ids
        ):
            safe_target = target.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
            rect = f"[{x1:.1f} {PAGE_HEIGHT-top2:.1f} {x2:.1f} {PAGE_HEIGHT-top1:.1f}]"
            objects[annotation_id] = (
                f"<< /Type /Annot /Subtype /Link /Rect {rect} /Border [0 0 0] "
                f"/A << /S /URI /URI ({safe_target}) >> >>"
            ).encode()
    maximum = max(objects)
    output = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0] * (maximum + 1)
    for number in range(1, maximum + 1):
        offsets[number] = len(output)
        output.extend(f"{number} 0 obj\n".encode() + objects[number] + b"\nendobj\n")
    xref_offset = len(output)
    output.extend(f"xref\n0 {maximum + 1}\n0000000000 65535 f \n".encode())
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode())
    output.extend(
        f"trailer\n<< /Size {maximum + 1} /Root 1 0 R /Info 9 0 R >>\n"
        f"startxref\n{xref_offset}\n%%EOF\n".encode()
    )
    return output


if __name__ == "__main__":
    pages = build_pages()
    OUTPUT.write_bytes(create_pdf(pages))
    print(f"Generated {OUTPUT} ({len(pages)} pages)")
