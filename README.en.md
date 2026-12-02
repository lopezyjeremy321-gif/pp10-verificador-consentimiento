# Cookie consent checker (PP10) · trackers before consent, Consent Mode v2 and GPC

A scanner that visits a store as a visitor in five scenarios (banner untouched, reject, accept, and two with the **Global Privacy Control** signal) and shows which marketing trackers fire **before the visitor chooses**, whether “reject” and GPC are respected, and how **Consent Mode v2** is set up. The scan is free; the paid service is the **fix** (Google Tag Manager + Consent Mode v2 + consent manager).

Case page: https://pp10-verificador-consentimiento.vercel.app/ · Spanish: https://pp10-verificador-consentimiento.vercel.app/es/ · [README en español](README.md)

> **Demo.** “Moda Guayacán (demo)” is an invented store; the Google, Meta and TikTok IDs are fake. **Not legal or DPO advice.**

## Measured results (`verificacion/resultados.json`)
| Measurement | Broken store | Fixed store |
|---|---|---|
| Marketing trackers before any choice | **3** (Google Analytics, Meta, TikTok) | **0** |
| Findings | 7 (5 high) | 0 |
| Advertising pixels with GPC on | 2 | 0 |
| “Reject” on the first layer | no | yes, same size as “Accept” |
| Consent Mode | granted by default, v2 signals missing | all 4 signals denied by default |

Acceptance criteria: **6 / 6**. Case page: axe **0 violations**. Tests: 9. Real vendor scripts with fake IDs, loaded from 127.0.0.1; the hosted copy blocks every third-party script with CSP.

Commands: [AGENTS.md](AGENTS.md) · Decisions: [DECISIONES.md](DECISIONES.md) · Pending: [PENDIENTES.md](PENDIENTES.md). MIT code.
