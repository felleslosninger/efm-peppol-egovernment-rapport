---
source_url: https://docs.peppol.eu/edelivery/codelists/v9.7/Peppol%20Code%20Lists%20-%20Participant%20identifier%20schemes%20v9.7.json
ingested: 2026-10-06
version: "Peppol Code Lists v9.7 (2026-07-02)"
sha256_utdrag: ee82ad3eda409928d14b2ab4676d68c4059be537315eab718ea2f8f8c5a47f18
note: "Utdrag (ordrett JSON) for ICD 0037, 0192, 0204, 0216, 0225."
sha256: 66400a97b53eaa196aecd9f73e8df67e0574ed0ba27bd01f084873dfebfb4623
---

```json
[
 {
  "schemeid": "FI:OVT",
  "iso6523": "0037",
  "country": "FI",
  "scheme-name": "LY-tunnus",
  "issuing-agency": "National Board of Taxes, (Verohallitus)",
  "initial-release": "1.0.0",
  "state": "removed",
  "deprecation-release": "8.9",
  "removal-date": "2024-12-31",
  "structure": "1) ICD 4 Digits, Organization code (8 digits, 1st-7th digit = number, 8th digit = check number), optional specifier for organisational unit (5 digits)\n- Example: 00371234567800001\n- 0037 Country code for Finland (ISO 6523  International Code Designator (ICD) value)\n- 12345678 Business ID without hyphen \n- 00001 Optional specifier for organisation unit (assigned by the organisation itself)",
  "display": "None",
  "examples": "0037:00371234567800001\n0037:1234567800001",
  "validation-rules": "RegEx: (0037)?[0-9]{7}-?[0-9][0-9A-Z]{0,5}\nCheck Digit: mod11 of 8-digit OrgCode (weights 2, 4, 8, 5, 10, 9, 7 [right to left] or 7, 9, 10, 5, 8, 4, 2, 1 [left to right])",
  "usage": "OVT identifier conforming to standard ISO6523.   \n- Constant 0037 (Finnish tax administration organisation code)\n- Finnish local tax ID, 8 characters with initial zero and no hyphen\n+K4:K5",
  "registrable": false
 },
 {
  "schemeid": "NO:ORG",
  "iso6523": "0192",
  "country": "NO",
  "scheme-name": "Organisasjonsnummer",
  "issuing-agency": "The Brønnøysund Register Centre",
  "initial-release": "2",
  "state": "active",
  "structure": "9 digits\nThe organization number consists of 9 digits where the last digit is a control digit calculated with standard weights, modulus 11. After this, weights 3, 2, 7, 6, 5, 4, 3 and 2 are calculated from the first digit.",
  "display": "None",
  "examples": "745707327",
  "validation-rules": "RegEx: [0-9]{9}\nCheck digit: mod11 (weights 3, 2, 7, 6, 5, 4, 3)",
  "registrable": true
 },
 {
  "schemeid": "DE:LWID",
  "iso6523": "0204",
  "country": "DE",
  "scheme-name": "Peppol-Leitweg-ID",
  "issuing-agency": "Koordinierungsstelle für IT-Standards (KoSIT)",
  "initial-release": "6",
  "state": "active",
  "structure": "Up to 46 alphanumeric characters\nFormat: <Up to 12 numeric characters>\"-\"<up to 30 alphanumeric characters>\"–\"<2 numeric characters>",
  "display": "Whole string",
  "validation-rules": "RegEx: [0-9]{2,12}(\\-[0-9A-Z]{0,30})?\\-[0-9]{2}",
  "usage": "The fine grained part is optional",
  "registrable": true
 },
 {
  "schemeid": "FI:OVT2",
  "iso6523": "0216",
  "country": "FI",
  "scheme-name": "OVTcode",
  "issuing-agency": "TIEKE- Tietoyhteiskunnan kehittamiskeskus ry",
  "initial-release": "8.1",
  "state": "active",
  "structure": "0037NNNNNNNNXXXXX\nThe code consists of three parts: Prefix 0037, the Business ID and an optional suffix.\nThe 0037 in the beginning is a fixed value. The next eight characters are the organization's Finnish Business ID (Business Identity Code) without a hyphen. An optional suffix up to five characters in the end of OVT code can be used, for example, to refer to a department, profit center or location of an organization unit. The organization can choose the values of the suffix itself and the organization must take care of the uniqueness of each ID it uses.\n\nThe length of the code is thus 12…17 characters.\n0037 = fixed prefix\nNNNNNNNN = Finnish Business ID (numbers only with possible leading zeros)\nXXXXX = optional suffix for organizational part ID [A…Z 0…9]",
  "display": "None",
  "validation-rules": "Character Repertoire: Capital letters A-Z, digits 0-9",
  "usage": "An example of OVT code: 003704944842TST01",
  "registrable": true
 },
 {
  "schemeid": "FR:CTC",
  "iso6523": "0225",
  "country": "FR",
  "scheme-name": "FRCTC Electronic Address",
  "issuing-agency": "AIFE (Agence pour l’Informatique Financière de l’Etat)",
  "initial-release": "9.1",
  "state": "active",
  "structure": "The identifier is alphanumeric with 130 characters maximum",
  "display": "The identification number is a concatenated string of the characters, without spaces and left justified",
  "validation-rules": "RegEx: [A-Z-a-z0-9_\\-]{1,130}",
  "usage": "The ICD registration will be updated, so that only the characters A-Z, a-z, 0-9 and special characters \"-\" and \"_\" will be allowed.",
  "registrable": true
 }
]
```
