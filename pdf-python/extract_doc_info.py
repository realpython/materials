from pypdf import PdfReader


def extract_information(pdf_path):
    pdf = PdfReader(pdf_path)
    information = pdf.metadata
    number_of_pages = len(pdf.pages)

    txt = f"""
    Information about {pdf_path}:

    Author: {information.author}
    Creator: {information.creator}
    Producer: {information.producer}
    Subject: {information.subject}
    Title: {information.title}
    Number of pages: {number_of_pages}
    """

    print(txt)
    return information


if __name__ == "__main__":
    path = "reportlab-sample.pdf"
    extract_information(path)
