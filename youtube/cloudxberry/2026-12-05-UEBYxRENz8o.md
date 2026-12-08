---
title: "WTF is Post-Quantum Cryptography?"
channel: "Cloud X Berry"
video_id: "UEBYxRENz8o"
url: "https://www.youtube.com/watch?v=UEBYxRENz8o"
upload_date: "2026-12-05"
duration: "1:50"
captions: "gemini-vertex"
track: "en"
fetched: "2026-12-08 (ap-yt-transcribe gemini-3-flash-preview)"
text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"
---

# WTF is Post-Quantum Cryptography?

## Transcript (Audio + Visual Slides)

[00:00]
**Audio**: When your phone connects to a website, both sides need a way to agree on a secret key. Public key cryptography lets them do that over the internet, even if someone else can see the connection. Then, faster encryption protects the actual messages and data.

[VISUAL @ 00:00]:
**Post-Quantum Cryptography**
Why today's encryption needs an upgrade
**your phone** (iPhone UI) -> **google.com server** (Server rack UI)
Connecting securely... TLS 1.3 handshake
ServerHello -> ClientHello

[VISUAL @ 00:05]:
**Certificate - *.google.com**
**Public Key** ECDSA - P-256
`04 3b 9f 2a e1 7e 58 d4 6b 91 e6 a3 5c 2f 77 18 ...`
[Locked key] icon between phone and server.

[VISUAL @ 00:10]:
**AES-256-GCM**
key `3f9a 7c21 e8b4 85d6`
**ciphertext** ~ 4 GB/s
`3451 bd1b 13c4 558a 67a6 2bc0 4290 5ecb f05c`
`3501 698a 943f 54b1 87f4 d471 692d 286e ac29`
`37b2 05f8 15ba 54f9 b482 8d12 8c09 f2f0 e42b`
`3862 b167 a625 d330 d890 36c4 a755 cc93 dd88`

[00:15]
**Audio**: A lot of today's public key security relies on RSA and elliptic curve cryptography. A sufficiently powerful quantum computer could use an algorithm called Shor's to break the math behind them. But there's no quantum computer today that can do that.

[VISUAL @ 00:15]:
**Connection is secure**
Subject Public Key Info: **RSA Encryption**
Subject Public Key Algorithm: **Elliptic Curve Public Key**
**RSA**
`n = p x q`
`61 x 53`
`3233`

[VISUAL @ 00:20]:
**quantum computer**
error-corrected qubits [Progress bar: sufficiently powerful]
`$ python3 shor.py`
`n = 3233`
[Timeline: today (locked icon) -> future (quantum computer icon)]

[00:29]
**Audio**: And recent U.S. government statements say companies working on frontier AI have reported discoveries affecting some cryptography in use, while also saying there's no immediate, widespread threat. Eight major companies—Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle—also issued a joint statement backing the U.S. government's call to adopt post-quantum standards and speed up the transition.

[VISUAL @ 00:30]:
**The Tech Briefing**
news.techbriefing.com/security
"Recent **U.S. government statements** say companies working on **frontier AI** have reported **discoveries affecting some cryptography in use**."
"Officials also said there is no immediate, widespread threat."

[VISUAL @ 00:41]:
**8 major companies**
Logos: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle.

[VISUAL @ 00:50]:
**Joint Statement** on post-quantum cryptography
"We back the U.S. government's call to **adopt post-quantum standards** and speed up the transition."
[Signed by the 8 logos]
[Progress bar: RSA - ECC -> post-quantum]

[00:56]
**Audio**: So, why prepare now? One reason is that attackers can copy encrypted data today and keep it. If they gain the ability to break the encryption years from now, they could try to read it then. This is called "harvest now, decrypt later." The other reason is that changing cryptography takes time. It's built into websites, phones, payment systems, and devices that can be hard to update. A company can't always swap out every old system overnight.

[VISUAL @ 01:00]:
**2026**
`harvest.pcap` saved in 2026 - 48 TB
[Quantum computer icon]
`packet 1,204 - TLS application data`
`ENCRYPTED`
`TLS 1.3 - RSA / ECC key`
**HARVEST NOW** button.

[VISUAL @ 01:10]:
**Cryptography Migration**
Replacing RSA & ECC with post-quantum algorithms (ML-KEM, ML-DSA)
Updating systems: 1,284 of 48,000
Time remaining: **about 7 years**
[x] Inventory where RSA & ECC are used
[x] Update TLS libraries
[ ] Replace certificates
[ ] Update firmware on devices
[ ] Retire old keys

[VISUAL @ 01:15]:
**RSA + ECC** connected to:
- **websites** (google.com)
- **phones** (iPhone)
- **payment systems** ($24.90 card reader)
- **devices** (Router/Camera: "firmware update failed: retry later")

[01:23]
**Audio**: The replacement is called post-quantum cryptography. Despite the name, it doesn't need a quantum computer. It runs on ordinary computers using new mathematical methods designed to resist both conventional and quantum attacks. NIST finalized three post-quantum standards in 2024. One helps systems establish shared keys. Two are used for digital signatures, which help verify that a message or software update came from the right source.

[VISUAL @ 01:24]:
**Security overview**
Connection - secure connection settings
The connection to this site is encrypted and authenticated using TLS 1.3, **X25519MLKEM768**, and AES_128_GCM.
`X25519 - classic` + `ML-KEM-768 - post-quantum`
[Quantum computer icon with "not needed" cross-out]

[VISUAL @ 01:30]:
**ordinary computers**
`$ openssl genpkey -algorithm ML-KEM-768 -out pq.key`
**new math: module lattices**
[Grid diagram with points]
"Find the closest point is hard, even for quantum" [quantum-safe label]

[VISUAL @ 01:37]:
**NIST** National Institute of Standards and Technology
- **ML-KEM** (FIPS 203): Module-Lattice-Based Key-Encapsulation Mechanism Standard
- **ML-DSA** (FIPS 204): Module-Lattice-Based Digital Signature Standard
- **SLH-DSA** (FIPS 205): Stateless Hash-Based Digital Signature Standard
August 13, 2024

[VISUAL @ 01:45]:
**Update available**
Signed by the publisher
**DIGITAL SIGNATURE**
[message] or [software update] -> [Signature verified - from the right source]

[01:49]
**Audio**: For organizations, the first steps are to find where vulnerable cryptography is being used, prioritize sensitive information that needs protection for years, and ask technology providers about their upgrade plans. For most people, there's no need to panic or stop using your usual apps. Keep your devices and software updated and follow security announcements from the services you use.

[VISUAL @ 01:50]:
**Organization - 1,240 systems**
Scanned: 1,240 | Vulnerable: 6 | PQ-ready: 1
- `vpn.corp.internal`: ECDH P-256 [VULNERABLE]
- `api.payments`: RSA-2048 [VULNERABLE]
- `db-cluster-01`: AES-256 [SAFE]
- `sso.corp`: RSA-2048 [VULNERABLE]
- `edge-gateway`: X25519MLKEM768 [PQ-READY]

[VISUAL @ 02:05]:
**Software Update**
iOS 26.2
"This update includes important security fixes..."
**security announcements**
Browser: "Security update available. Restart to apply fixes for 3 vulnerabilities."

[02:11]
**Audio**: This is a long transition already underway. The goal is to upgrade the internet's cryptography before future technology makes today's methods unsafe.

[VISUAL @ 02:11]:
**Timeline**
- **2016**: NIST opens its post-quantum competition [done]
- **2022**: First algorithms selected [done]
- **2024**: FIPS 203, 204, 205 published [done]
- **today**: Browsers and clouds roll out ML-KEM [underway]
- **2030**: RSA & ECC deprecated (NIST plan) [planned]
- **2035**: RSA & ECC disallowed [Goal: the internet's crypto upgraded]
- **Q-day?**: A big quantum computer could break today's methods [date unknown]
