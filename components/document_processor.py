
import re
from io import BytesIO

import fitz
import numpy as np
from PIL import Image
import streamlit as st


@st.cache_resource
def get_ocr_engine():
    from rapidocr import RapidOCR
    return RapidOCR()


def run_ocr(image):

    result = get_ocr_engine()(np.array(image))

    if result is None or not result.txts:
        return ""

    return "\n".join(
        str(item) for item in result.txts if item
    )


def page_rows(page):
    """Rebuild visual rows so that table cells stay on one line."""
    rows, last = [], None
    for word in sorted(page.get_text("words"), key=lambda w: (w[1] + w[3]) / 2):
        middle = (word[1] + word[3]) / 2
        if last is None or middle - last > 4:
            rows.append([])
            last = middle
        rows[-1].append(word)
    return "\n".join(
        " ".join(w[4] for w in sorted(row, key=lambda w: w[0]))
        for row in rows
    )


def extract_document_text(uploaded_file):

    content = uploaded_file.getvalue()
    filename = uploaded_file.name.lower()

    pages = []

    if filename.endswith(".pdf"):

        doc = fitz.open(
            stream=content,
            filetype="pdf"
        )

        if doc.page_count > 10:
            raise ValueError("Maximum 10 PDF pages allowed.")

        for number, page in enumerate(doc):

            text = page_rows(page).strip()

            if len(text) < 30:

                pix = page.get_pixmap(
                    matrix=fitz.Matrix(2, 2),
                    alpha=False
                )

                image = Image.open(
                    BytesIO(pix.tobytes("png"))
                ).convert("RGB")

                text = run_ocr(image)

            pages.append(
                f"PAGE {number + 1}\n{text}"
            )

        doc.close()

    elif filename.endswith((".png", ".jpg", ".jpeg")):

        image = Image.open(
            BytesIO(content)
        ).convert("RGB")

        pages.append(run_ocr(image))

    else:
        raise ValueError("Unsupported file format.")

    return "\n\n".join(pages)


def find_incomplete_items(text):
    """Item rows that lack a quantity, rate or amount (digital PDFs)."""
    rows, inside = [], False
    money = r"(?:₹|Rs\.?|\$)?\s*[\d,]+(?:\.\d+)?"
    for line in text.splitlines():
        line = line.strip()
        if re.match(r"item\b.*amount", line, re.I):
            inside = True
        elif re.match(r"sub\s*-?total", line, re.I):
            break
        elif inside and line and not re.search(
            rf"\s\d+\s+{money}\s+{money}$", line
        ):
            rows.append(" ".join(line.split()))
    return rows


def parse_invoice_fields(text):

    text = text.replace("\u200b", "")
    money = r"\s*[:\-]?\s*(?:INR|Rs\.?|₹|USD|\$)?\s*([0-9][0-9,]*(?:\.\d{1,2})?)"
    date = r"(\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{1,2}\s+[A-Za-z]{3,9}\s+\d{4})"

    patterns = {
        "invoice_number": (
            r"(?:invoice\s*(?:no\.?|number|#)|inv\s*#)"
            r"\s*[:#\-]?\s*([A-Z0-9][A-Z0-9/-]+)"
        ),
        "po_number": (
            r"(?:order\s*no\.?|p\.?o\.?\s*(?:no\.?|number))"
            r"\s*[:#\-]?\s*([A-Z0-9][A-Z0-9/-]+)"
        ),
        "invoice_date": r"(?<!due )\bdate\s*[:\-]?\s*" + date,
        "subtotal": r"\bsub\s*-?total" + money,
        "total_amount": (
            r"(?:grand\s*total|total\s*amount|amount\s*due|net\s*payable|"
            r"(?<!sub )(?<!sub-)\btotal(?!\s*tax))" + money
        ),
        # Single tax line only; split CGST/SGST needs manual entry.
        "tax_amount": (
            r"(?:total\s*tax|tax\s*amount|\bI?GST)"
            r"(?:\s*\([^)\n]*\))?" + money
        ),
    }

    fields = {}

    for name, pattern in patterns.items():

        match = re.search(
            pattern,
            text,
            re.IGNORECASE
        )

        fields[name] = (
            match.group(1).strip()
            if match else None
        )

    seller = re.search(
        r"(?:seller|vendor|supplier)\s*:\s*(.+)", text, re.IGNORECASE
    )
    vendor = seller.group(1).strip() if seller else None

    if not vendor:
        for line in text.splitlines():
            line = line.strip()
            if (
                len(line) > 2
                and not line.startswith("PAGE ")
                and not re.search(
                    r"invoice|date|total|amount|tax|gst|bill",
                    line, re.IGNORECASE
                )
            ):
                vendor = line
                break

    fields["vendor"] = vendor
    fields["raw_text"] = text
    fields["is_purchase_order"] = bool(
        re.search(r"purchase\s+order\s*$", text, re.I | re.M)
    )
    fields["incomplete_items"] = find_incomplete_items(text)

    return fields
