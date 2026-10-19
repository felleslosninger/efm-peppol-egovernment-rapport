---
title: Overvåking
description: ""
summary: ""
product: eFormidling
sidebar: eformidling_sidebar
sha256: 1ea9d1ec38b42c68c3c8189a10553ab618408af7ab3de3ee754caf7d79fe4d03
---

Denne siden hva som skal til for å overvåke integrasjonspunktet.

Integrasjonspunktets støttetjenester inkluderer tjenester som kan brukes for å overvåke integrasjonspunktet:

| Tjeneste                 | Beskrivelse                                          |
|--------------------------|------------------------------------------------------|
| /manage/health           | Helsestatus UP (`HTTP 200`) eller DOWN (`HTTP 503` ) |
| /manage/health/liveness  | Status for Kubernetes liveness probe                 |
| /manage/health/readiness | Status for Kubernetes readiness probe                |
| /manage/metrics          | Diverse målinger                                     |
| /manage/prometheus       | Diverse målinger for Prometheus                      |

Integrasjonspunktet logg kan også overvåkes. Integrasjonspunktet logger både til fil og til standard output (STDOUT).

## Neste steg

- [Automatisk oppgradering](automatisk_oppgradering) (anbefalt)
- [Sikkerhetskopi](sikkerhetskopi) (anbefalt)
