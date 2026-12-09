from pypdf import PdfWriter


def add_encryption(input_pdf, output_pdf, password):
    pdf_writer = PdfWriter(clone_from=input_pdf)
    pdf_writer.encrypt(user_password=password, algorithm="AES-256")
    pdf_writer.write(output_pdf)


if __name__ == "__main__":
    add_encryption(
        input_pdf="reportlab-sample.pdf",
        output_pdf="reportlab-encrypted.pdf",
        password="twofish",
    )
