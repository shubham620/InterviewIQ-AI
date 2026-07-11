import fitz


def extract_job_text(job_file) -> str:
    file_name = job_file.name.lower()

    if file_name.endswith(".txt"):
        return job_file.getvalue().decode(
            "utf-8",
            errors="ignore"
        )

    if file_name.endswith(".pdf"):
        text = ""

        document = fitz.open(
            stream=job_file.getvalue(),
            filetype="pdf"
        )

        for page in document:
            page_text = page.get_text("text")

            if isinstance(page_text, str):
                text += page_text

        document.close()

        return text

    raise ValueError(
        "Unsupported job description file format."
    )