from pypdf import PdfWriter


def merge_pdfs(paths, output):
    pdf_writer = PdfWriter()

    for path in paths:
        pdf_writer.append(path)

    pdf_writer.write(output)


if __name__ == "__main__":
    paths = ["document1.pdf", "document2.pdf"]
    merge_pdfs(paths, output="merged.pdf")
