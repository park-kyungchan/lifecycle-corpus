---
title: "Extracting Input Form Fields from PDF"
source_url: "https://community.palantir.com/t/2942"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-02-19"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "bcc42a77a8f9fa1dbc30adc7f49ec2dc772be0bf14773ec4d648630ee2729829"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=False"
use_restriction: "none"
notes: "Rendered mode=staff (3 of 3 regular posts); usernames omitted."
---
# Extracting Input Form Fields from PDF

---

<!-- post 1 group=Palantirians admin=False moderator=False created=2025-02-19T17:47:07.516Z updated=2025-02-19T17:47:07.516Z -->

This is not an OCR/VLM question: I have a PDF with input fields. When I run the pipeline builder extract text from PDF block, I get all the text EXCEPT for what’s in these input fields. With PyMuPDF, I can get these forms out as widgets (see PyMuPDF docs, can’t add links). Any support for getting these input fields out of a PDF in PB at the moment? Or would I need to write a UDF to get these out. Image from my PDF below. For reference, the PB board will pull out “6 City, state, and ZIP code” but it will not find the text in the widget (“Input Field”)

[![Screenshot 2025-02-19 at 12.42.59 PM](https://canada1.discourse-cdn.com/palantir/original/2X/3/312f5fcd529bb13bc55506379e6fa899e5449bbc.png)Screenshot 2025-02-19 at 12.42.59 PM398×134 10.8 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/312f5fcd529bb13bc55506379e6fa899e5449bbc.png)

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2025-02-19T18:05:56.058Z updated=2025-02-19T18:05:56.058Z -->

Hi @user. Unfortunately, the only way to use a custom model for PDF extraction is to create a UDF.

Out of curiosity, when you say the field is “missing”, what do you mean?

[Similar post that might interest you](https://community.palantir.com/t/extract-text-from-pdf-in-pipeline-builder/760/2)

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2025-02-19T20:34:29.544Z updated=2025-02-19T20:34:29.544Z -->

here’s a small (notional) snippet of what the extract PDF board gets me. Note this is just pulling the text out of the PDF, not using OCR or a VLM:

\r\n6 City, state, and ZIP code\r\nRequester’s name and address (optional)\r\n7 List account number(s) here (optional)

you can see that in the extracted text, “Input Field” is not showing up. Using the script below (PyMuPDF) I can extract these widgets and I can find the following field:

---

## Field name: topmostSubform[0].Page1[0].f1_09[0]

Field type: 7

**Field value: Input Field**

Whatever the **PDF text extraction** board is doing under the hood, it’s not pulling data from these form fields. Based on my experimentation here, it appears that the forms (or widgets as they’re known in PyMuPDF terms) are not part of the raw text of a PDF, so extracting these fields through **PDF text extraction** board and actually inserting them at the correct position seems tricky

==PyMuPDF function code for reference==

import fitz  # PyMuPDF

def extract_fields_from_pdf(pdf_path):

# Open the PDF file

document = fitz.open(pdf_path)

```
for page_num in range(len(document)):
    page = document.load_page(page_num)
    widgets = page.widgets()

    if widgets:
        for widget in widgets:
            print(f"Field name: {widget.field_name}")
            print(f"Field type: {widget.field_type}")
            print(f"Field value: {widget.field_value}")
            print("---")

document.close()

```
