from pypdf import PdfReader, PdfWriter


def rotate_pages(pdf_path):
    pdf_reader = PdfReader(pdf_path)
    pdf_writer = PdfWriter()

    # Rotate page 90 degrees to the right
    page_1 = pdf_reader.pages[0].rotate(90)
    pdf_writer.add_page(page_1)

    # Rotate page 90 degrees to the left
    page_2 = pdf_reader.pages[1].rotate(-90)
    pdf_writer.add_page(page_2)

    # Add a page in normal orientation
    pdf_writer.add_page(pdf_reader.pages[2])

    pdf_writer.write("rotate_pages.pdf")


if __name__ == "__main__":
    path = "Jupyter_Notebook_An_Introduction.pdf"
    rotate_pages(path)
