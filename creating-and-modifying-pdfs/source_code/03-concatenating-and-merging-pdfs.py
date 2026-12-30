# -------------------------------------
# Adding Whole PDF Files With PdfWriter
# -------------------------------------

from pypdf import PdfWriter

pdf_writer = PdfWriter()

# ---------------------------------
# Concatenating PDFs With .append()
# ---------------------------------

from pathlib import Path  # noqa

reports_dir = (
    Path.home()
    / "creating-and-modifying-pdfs"
    / "practice_files"
    / "expense_reports"
)

for path in reports_dir.glob("*.pdf"):
    print(path.name)

expense_reports = sorted(reports_dir.glob("*.pdf"))

for path in expense_reports:
    print(path.name)

pdf_writer = PdfWriter()

for path in expense_reports:
    pdf_writer.append(path)

pdf_writer.write("expense_reports.pdf")


# --------------------------
# Merging PDFs With .merge()
# --------------------------

from pathlib import Path  # noqa

from pypdf import PdfWriter  # noqa

report_dir = (
    Path.home()
    / "creating-and-modifying-pdfs"
    / "practice_files"
    / "quarterly_report"
)

report_path = report_dir / "report.pdf"
toc_path = report_dir / "toc.pdf"

pdf_writer = PdfWriter()
pdf_writer.append(report_path)

pdf_writer.merge(1, toc_path)

pdf_writer.write("full_report.pdf")
