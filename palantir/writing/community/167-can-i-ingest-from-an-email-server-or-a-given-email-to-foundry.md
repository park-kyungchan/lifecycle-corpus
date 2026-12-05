---
title: "Can I ingest from an email server or a given email to Foundry?"
source_url: "https://community.palantir.com/t/167"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-04-29"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "6b2535b180aebed83ca9e6317805c425d9861e98ffa96da8d1a02d0c3a1fc349"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (8 of 10 regular posts); usernames omitted."
---
# Can I ingest from an email server or a given email to Foundry?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-04-29T17:16:04.313Z updated=2024-04-29T17:33:59.486Z -->

I have some email inbox that I would like to ingest in Foundry, so that my users can send attachment to process in a pipeline.

Is there a way to ingest emails e.g. by monitoring and ingesting the content of an email inbox, in Foundry ?

---

<!-- post 2 group=Palantirians admin=False moderator=False created=2024-04-30T15:54:47.216Z updated=2024-04-30T15:54:47.216Z -->

As of 4/30/24 there is no email connector. Your best bet is to use external transforms with python to hit your mail server API, or to save the emails into an S3 bucket (or similar) and ingest them from there into Foundry.

---

<!-- post 4 group=Palantirians admin=False moderator=True created=2024-10-10T12:42:08.423Z updated=2024-10-10T12:44:45.748Z -->

If you are connecting to outlook you can use the [Microsoft Graph API](https://learn.microsoft.com/en-us/graph/use-the-api) via a [REST source](https://www.palantir.com/docs/foundry/available-connectors/rest-apis/#rest-api-source) in Foundry to connect.

There is also an [available connector](https://www.palantir.com/docs/foundry/available-connectors/gmail/)  for Gmail.

---

<!-- post 5 group=Palantirians admin=False moderator=True created=2024-10-10T13:17:38.505Z updated=2024-10-10T13:17:38.505Z -->

As a reply to myself, here is a specific example with Exchange for instance:

[https://community.palantir.com/t/ms-exchange-online-to-foundry/386/3](https://community.palantir.com/t/ms-exchange-online-to-foundry/386/3)

---

<!-- post 7 group=Palantirians admin=False moderator=True created=2024-10-28T07:42:36.259Z updated=2024-10-28T07:43:29.796Z -->

Note: In case you want to stream the email to Foundry - which is a different approach than batch but likely useful in some scenario - you can likely use compute module to host and run the docker in Foundry as well

[https://community.palantir.com/t/streaming-from-on-prem-dashboard-service/1402/3](https://community.palantir.com/t/streaming-from-on-prem-dashboard-service/1402/3)

---

<!-- post 8 group=Palantirians admin=False moderator=True created=2025-01-14T14:37:07.545Z updated=2025-01-14T14:37:07.545Z -->

Some basic code snippets at least to test the connection. It won’t save anything on the output put at least will let you test the “connection” alone.

```
from myproject.datasets import utils_receive, utils_send

@external_systems(
    mail_source=Source("ri.magritte..source.XXXX")
)
@transform(
    out=Output(
        "/path/example_to_ingest"
    ),
)
def compute(mail_source, out):
    # Extract information for the connection
    email = mail_source.get_secret("additionalSecretAccountEmail")
    password = mail_source.get_secret("additionalSecretAccountPassword")
    url= "URL_OF_EMAIL_SERVER"

    logging.info("trying to connect via IMAP SSL")
    utils_receive.connect_IMAP_SSL(email, password, url) # 993

    logging.info("trying to connect via IMAP NO SSL")
    utils_receive.connect_IMAP_NO_SSL(email, password, url) # 143

    logging.info("trying to connect via SMTP SSL")
    utils_send.connect_SMTP_SSL(email, password, url)

```

utils_receive.py

```
def connect_IMAP_SSL(username="your_email@example.com", password="your_password", imap_url="imap.example.com"):

    ''' 
    # FOR TESTING ONLY
    # Create an SSL context that does not verify certificates
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    
    # Create an IMAP4 class with SSL using the custom context
    mail = imaplib.IMAP4_SSL(imap_url, ssl_context=context)
    '''

    # Create an IMAP4 class with SSL
    imaplib.Debug = 4
    mail = imaplib.IMAP4_SSL(imap_url)

    # Authenticate
    mail.login(username, password)

    # Select the mailbox you want to check
    mail.select("inbox")

    # Search for specific emails
    status, messages = mail.search(None, "ALL")

    # Convert messages to a list of email IDs
    email_ids = messages[0].split()

    for email_id in email_ids:
        # Fetch the email by ID
        status, msg_data = mail.fetch(email_id, "(RFC822)")

        for response_part in msg_data:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])
                # Decode the email subject
                subject, encoding = decode_header(msg["Subject"])[0]
                if isinstance(subject, bytes):
                    subject = subject.decode(encoding if encoding else "utf-8")
                print("Subject:", subject)

    # Close the connection and logout
    mail.close()
    mail.logout()

def connect_IMAP_NO_SSL(username="your_email@example.com", password="your_password", imap_url="imap.example.com"):
    # Create an IMAP4 class without SSL
    mail = imaplib.IMAP4(imap_url)
    # Authenticate
    mail.login(username, password)

    # Select the mailbox you want to check
    mail.select("inbox")

    # Search for specific emails
    status, messages = mail.search(None, "ALL")

    # Convert messages to a list of email IDs
    email_ids = messages[0].split()

    for email_id in email_ids:
        # Fetch the email by ID
        status, msg_data = mail.fetch(email_id, "(RFC822)")
        
        for response_part in msg_data:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])
                # Decode the email subject
                subject, encoding = decode_header(msg["Subject"])[0]
                if isinstance(subject, bytes):
                    subject = subject.decode(encoding if encoding else "utf-8")
                print("Subject:", subject)

    # Close the connection and logout
    mail.close()
    mail.logout()

```

utils_send.py

```

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

def connect_SMTP_SSL(username="your_email@example.com", password="your_password", smtp_url="smtp.example.com", recipient="myemail@domain.com"):
    # Create the email
    msg = MIMEMultipart()
    msg["From"] = username
    msg["To"] = recipient
    msg["Subject"] = "Test Email"

    # Body of the email
    body = "This is a test email from Python script."
    msg.attach(MIMEText(body, "plain"))

    # Connect to the SMTP server
    server = smtplib.SMTP(smtp_url, 587)
    server.starttls()
    server.login(username, password)

    # Send the email
    server.sendmail(msg["From"], msg["To"], msg.as_string())

    # Disconnect from the server
    server.quit()

```

---

<!-- post 9 group=Palantirians admin=False moderator=False created=2025-04-29T20:24:34.911Z updated=2025-04-29T20:24:34.911Z -->

Hi @user , regarding the SMTP approach, if we want to use a DNS domain there’s a warning about only HTTP/HTTPS traffic being supported (see screenshot). SMTP isn’t HTTPS, so I’m curious what you used for the egress policy for your example?

[![image](https://canada1.discourse-cdn.com/palantir/optimized/2X/3/3a858ee785d555ed693c3cbdcc40663288cfadac_2_690x282.png)image1166×478 31 KB](https://canada1.discourse-cdn.com/palantir/original/2X/3/3a858ee785d555ed693c3cbdcc40663288cfadac.png)

---

<!-- post 10 group=Palantirians admin=False moderator=True created=2025-05-07T07:54:06.875Z updated=2025-05-07T07:54:06.875Z -->

Here we are using SSL over SMTP, so this should “work”. Can you try and see if you hit a blocker ? That shouldn’t be a problem here ![:slight_smile:](https://emoji.discourse-cdn.com/apple/slight_smile.png?v=14)
