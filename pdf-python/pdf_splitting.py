from pypdf import PdfReader, PdfWriter


def split(path, name_of_split):
    pdf = PdfReader(path)
    for page_number, page in enumerate(pdf.pages):
        pdf_writer = PdfWriter()
        pdf_writer.add_page(page)
        pdf_writer.write(f"{name_of_split}{page_number}.pdf")


if __name__ == "__main__":
    path = "Jupyter_Notebook_An_Introduction.pdf"
    split(path, "jupyter_page")
