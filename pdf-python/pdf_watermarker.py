from pypdf import PdfReader, PdfWriter


def create_watermark(input_pdf, output, watermark):
    watermark_page = PdfReader(watermark).pages[0]
    pdf_writer = PdfWriter(clone_from=input_pdf)

    # Watermark all the pages
    for page in pdf_writer.pages:
        page.merge_page(watermark_page)

    pdf_writer.write(output)


if __name__ == "__main__":
    create_watermark(
        input_pdf="Jupyter_Notebook_An_Introduction.pdf",
        output="watermarked_notebook.pdf",
        watermark="watermark.pdf",
    )
