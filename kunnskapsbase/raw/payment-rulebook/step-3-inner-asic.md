---
source_url: https://github.com/anskaffelser/payment-g1-package/blob/master/steps/step_3.adoc
ingested: 2026-10-06
note: "Utdrag (ordrett) av anskaffelser/payment-g1-package, branch master; lenkjer og referanseliste utelatne."
sha256: 11f52202eb1526ea9d898157da4c24ec9be50a67ee8b8dc7b23d6d732690b39b
---

# Step 3 - Create inner ASiC

Technical specification: Type of ASiC: ASiC-E · Type of signature: CAdES · Hashing of content: SHA-256 · Hashing of manifest: SHA-256

Content of `inner-asic.asice`:
* `mimetype` - According to ASiC standard
* `metadata.xml` - Metadata document
* `content.xml` - ISO 20022 document
* `META-INF/ASiCManifest*.xml` - ASiC manifest
* `META-INF/*signature*.p7s` - Signature

Multiple signatures: In the case of multiple signatures are the amount of files containing ASiC manifest and signature multiplied according to the amount of signatures. (ETSI TS 102 918 6.3.2)

Changelog: 2017-05-11 Initial version. 2017-05-13 Update to reflect inclusion of metadata document.
