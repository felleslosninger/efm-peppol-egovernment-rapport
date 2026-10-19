---
source_url: https://github.com/anskaffelser/payment-g1-package/blob/master/steps/step_5.adoc
ingested: 2026-10-06
note: "Utdrag (ordrett) av anskaffelser/payment-g1-package, branch master; lenkjer og referanseliste utelatne."
sha256: 2a296e597b62f28bda614ea634456151d73bfbe3582184e57f47be756c3d0057
---

# Step 5 - Create outer ASiC

Key store used in step 3 is reused in this step for both integrity and confidenciality.

Encryption: AES256-GCM (read and write).

Method: For encryption is CMS used. Encryption using XML Encryption is not allowed.
Prefix/Location: ... prefix encryptet content with `META-INF/EncrptedDataObject/` in addition to postfix is expected.
Postfix/Extension: Files encryptet using CMS is postfixed `.p7m`.
Mime type: In the ASiC-E manifest is the mime type of the source content used, not mime type of the encryption method used.
Manifest: Hash for ASiC-E manifest of encrypted content is generated *after* encryption. This allows to validate the integrity of ASiC-E without having to decrypt content.

Content of `outer-asic.asice`:
* `mimetype` - According to ASiC standard
* `sbdh.xml` - Inner SBDH
* `content.asice.p7m` - Encrypted inner ASiC
* `META-INF/ASiCManifest*.xml` - ASiC manifest
* `META-INF/*signature*.p7s` - Signature
