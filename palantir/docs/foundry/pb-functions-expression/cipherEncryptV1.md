---
title: "Documentation | Pipeline Builder Expressions > Cipher encrypt"
source_url: "https://www.palantir.com/docs/foundry/pb-functions-expression/cipherEncryptV1/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Cipher encrypt

> Supported in: Batch, Faster, Streaming

Encrypts expression with cipher.

**Expression categories:** Other

## Declared arguments

* **Cipher license rid:** Cipher license to use.<br>*ResourceIdentifier*
* **Expression:** Expression to apply cipher encryption on.<br>*Expression\<String>*

**Output type:** *Cipher Text*

## Examples

### Example 1: Base case

**Argument values:**

* **Cipher license rid:** ri.bellaso.main.cipher-license.1-encrypt
* **Expression:** `string`

| string | **Output** |
| ----- | ----- |
| bar | CIPHER::ri.bellaso.main.cipher-channel.1::OCRBIW3iHDltOGa6MEHwb7f/Dw==::CIPHER |

***

### Example 2: Null case

**Argument values:**

* **Cipher license rid:** ri.bellaso.main.cipher-license.1-encrypt
* **Expression:** `string`

| string | **Output** |
| ----- | ----- |
| *null* | *null* |

***
