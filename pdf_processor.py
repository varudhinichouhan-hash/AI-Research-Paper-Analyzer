import pymupdf


def extract_text_from_pdf(pdf_path):
    document = pymupdf.open(pdf_path)

    text = ""

    for page_number, page in enumerate(document):
        page_text = page.get_text()
        text += f"\n\n--- Page {page_number + 1} ---\n\n"
        text += page_text

    document.close()

    return text



