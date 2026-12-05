---
title: "Dynamically generate a PDF to download from Workshop?"
source_url: "https://community.palantir.com/t/5379"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2025-11-04"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "318eb58d7909093547a3653fee1348d7f1a332e8399fa1ddfc43155666a3998a"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (2 of 3 regular posts); usernames omitted."
---
# Dynamically generate a PDF to download from Workshop?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2025-11-04T19:49:57.707Z updated=2025-11-04T19:49:57.707Z -->

I want to generate a PDF on the fly, dynamically, on a user click. This PDF should be downloaded by the user once generated.

How can I write such function ?

---

<!-- post 2 group=Palantirians admin=False moderator=True created=2025-11-04T19:50:01.431Z updated=2025-11-04T19:50:01.431Z -->

You need to create a function that will generate this PDF and return it as base64 to Workshop.

Here is the example code

```
import base64
from weasyprint import HTML, CSS
from PyPDF2 import PdfReader, PdfWriter  # v3.0.0+
import io
from functions.api import function, String, OntologyEdit, Attachment
from ontology_sdk import FoundryClient
import pathlib
from .image import BASE_64_IMAGE
import font_roboto
from weasyprint.text.fonts import FontConfiguration
import fitz
import uuid
from ontology_sdk.ontology.objects import DummyAttachmentsAa
import tempfile
import os

# import io
# import base64
# from weasyprint import HTML, CSS
# from weasyprint.text.fonts import FontConfiguration
# import fitz  # PyMuPDF

def roboto_fontface_css():
    return """
    @import url('https://fonts.googleapis.com/css?family=Roboto');
    """

@function
def generatePDFasBase64() -> str:
    html_input = """
    <html>
        <head></head>
        <body>
            <h1>Hello, PDF!</h1>
            <p>This PDF was generated from scratch.</p>
        </body>
    </html>
    """

    uncompressed = False
    optimize_images = False
    font_config = FontConfiguration()
    font_css = roboto_fontface_css()
    body_css = "body { font-family: 'Roboto', sans-serif; }"
    full_css = font_css + body_css

    pdf_io = io.BytesIO()
    HTML(string=html_input).write_pdf(
        pdf_io,
        uncompressed_pdf=uncompressed,
        optimize_images=optimize_images,
        stylesheets=[CSS(string=full_css, font_config=font_config)],
        font_config=font_config,
        pdf_forms=True,
        pdf_version="1.4"
    )

    doc = fitz.open(stream=pdf_io.getvalue(), filetype="pdf")
    output_bytes = doc.tobytes(garbage=4, clean=True)
    doc.close()

    # Base64 encode
    return base64.b64encode(output_bytes).decode("ascii")

```

You can then configure a button in Workshop to export it.

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/f/f360a05183717cea363ca7354a85ced9df26f6dc_2_547x500.png)image1298×1186 107 KB](https://canada1.discourse-cdn.com/palantir/original/2X/f/f360a05183717cea363ca7354a85ced9df26f6dc.png)
