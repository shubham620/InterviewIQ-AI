import fitz


def extract_resume_text(pdf_file) -> str:
    document = fitz.open(stream=pdf_file.read(), filetype="pdf")

    pages: list[str] = []

    for page in document:
        page_text = page.get_text()

        if isinstance(page_text, str):
            pages.append(page_text)

    document.close()

    return "\n".join(pages)