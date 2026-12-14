---
title: Ayllu Counsel
emoji: 💠
colorFrom: green
colorTo: yellow
sdk: docker
app_port: 7860
pinned: false
license: apache-2.0
short_description: Legal Matter Command. 11 seats. Psyche neural. Conjecture 1.
tags:
  - agent-council
  - holographic
  - governance
  - fail-closed
  - quechua
  - legal
  - neural-symbolic
---

<!-- szl:header v1 -->
<!-- Native identity: szl-brand@4309f6fce89179331b0b3ed8c99494e76c5be256; Orbit v2 icon. -->
<p>
  <a href="https://github.com/szl-holdings">
    <img src="https://raw.githubusercontent.com/szl-holdings/szl-brand/4309f6fce89179331b0b3ed8c99494e76c5be256/kit/logos/orbit-v2/suite/szl-icon-32.svg" alt="SZL Holdings — Orbit v2" width="32" height="32" />
  </a>
</p>

**Control before action. Evidence after.**

[Product](https://a-11-oy.com) · [Proof](https://a11oy.net) · [GitHub organization](https://github.com/szl-holdings)
<!-- /szl:header -->

<!-- Native identity: szl-brand@4309f6fce89179331b0b3ed8c99494e76c5be256; Orbit v2 icon sha256 6e2b7d72a3af3d9602b79de41df0194ede6496a9661f057108ec224c0efc92e6 (the icon in the szl:header block above). -->

# Ayllu · Agent Council

Explore an eleven-seat software council, a legal-matter workspace and memory experiments with explicit evidence and action boundaries.

**Artifact:** Agent council and legal-matter application · **Stage:** Software · backend and action admission remain separate

[Explore in Command Lab](https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab) · [Build](https://github.com/szl-holdings/ayllu) · [Evidence](https://github.com/szl-holdings/ayllu/blob/55178e2edc6dc11edfe40065f88d4c9cda33b004/README.md)

## Scope and data boundary

The documented scope is an eleven-seat agent council, a legal-matter workspace, and memory experiments with explicit evidence and action boundaries. The excerpt does not establish a clinical designation or data-acceptance policy. Non-clinical status, synthetic-only status, and claims of no PHI or no patient data are UNKNOWN.

## Before you use it

- The eleven seats are roles on one routed backend, not eleven separately trained models.
- Live output requires a reachable configured backend. Missing dependencies remain SOFTWARE or UNAVAILABLE; model output remains unverified.
- Protected state changes retain two-person attestation and Human Lock. Receipts remain UNSIGNED, and Λ remains Conjecture 1.

## Run and verify

Python 3.11 or newer. CI runs 3.12 and the Space image's 3.15.

## What this is NOT

- The eleven seats are not eleven separately trained models; they are roles on one routed backend.
- Live output is not available without a reachable configured backend. With no backend configured, every seat answers SOFTWARE, labeled so; missing dependencies remain SOFTWARE or UNAVAILABLE, and model output remains unverified.
- Receipts remain UNSIGNED unless a Cosign signer is injected. The verifier does not check signatures or the SHA3-256 digest.
- Λ is not presented as proven; it remains Conjecture 1.
- Protected state changes are not single-person actions; they retain two-person attestation and Human Lock. Backend and action admission remain separate.

```bash
python -m venv .venv
. .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e '.[test]'    # the Space image installs requirements.txt (same runtime deps)
python -m ayllu.selftest
python -m pytest
uvicorn ayllu.space:app --host 127.0.0.1 --port 7860
```

`ayllu.space:app` is the Space entrypoint (the Dockerfile `CMD`). On top of
`app:app` it serves `/healthz`, `/livez`, `/api/v1/counsel/eval`,
`/api/v1/ayllu/production` and the Psyche extras (`/api/v1/psyche/cogitate`,
`lattice`, `ruray`, `kutiy`, `yuyariy`, `ship`). The full route list is at
`/docs`. With no backend configured every seat answers SOFTWARE, labeled so.

Replay a receipt. The verifier recomputes the payload's SHA-256 and exits 2 if
it differs from `payloadSha256`, if a field is malformed, or if the receipt
claims `signed: true` with no signatures. It does not check signatures or the
SHA3-256 digest; receipts stay UNSIGNED unless a Cosign signer is injected
(`HONEST_DISCLOSURE.md`).

```bash
curl -s -X POST http://127.0.0.1:7860/api/v1/ayllu/ask \
  -H 'content-type: application/json' \
  -d '{"prompt": "what is your remit?", "persona": "Yupaq"}' \
  | python -c 'import json, sys; json.dump(json.load(sys.stdin)["receipt"], sys.stdout)' \
  | python scripts/verify_receipt.py
```

The technical body below is retained verbatim from an earlier revision. Where
its run commands differ (a Windows shell, `uvicorn app:app`, which does not
serve `/healthz`), this section is current.

<details>
<summary>Technical details and original evidence</summary>

The retained source below is exact and may contain historical observations. Its dates, use restrictions, licenses and evidence boundaries continue to apply.

<!-- SZL-PRESERVED-TECHNICAL-BODY:START -->

# Ayllu Counsel

**Ayllu** (Quechua): a self-governing kinship community. This is SZL Holdings'
evidence-bound holographic agent counsel — eleven named seats around a khipu
knot, fail-closed Λ-gate, debate-then-converge, UNSIGNED-honest receipts —
plus **Legal Matter Command**, the live continuance of retired Counsel, plus
**Psyche**: a stdlib neural-symbolic architecture (Yuyay associative memory,
Tinku fail-closed morphisms, typed hypergraph of eleven seats).

- Product origin: [a-11-oy.com](https://a-11-oy.com)
- Proof origin: [a11oy.net](https://a11oy.net)
- Source: [github.com/szl-holdings/ayllu](https://github.com/szl-holdings/ayllu)
- Space: [SZLHOLDINGS/ayllu](https://huggingface.co/spaces/SZLHOLDINGS/ayllu)

Λ uniqueness is **Conjecture 1** and is never a theorem.

Retired Counsel (`platform/artifacts/counsel`) is SUPERSEDED and **retained**.
This organ is the continuance. The eleven seats are not deleted.

## What you get

| Surface | What it is |
|---|---|
| `GET /` | 0-CDN holographic council chamber |
| `GET /counsel` | Legal Matter Command — live docket, Allodial, Grok 4.7, Human Lock |
| `GET /psyche` | Neural-symbolic psyche — imprint, dual Hopfield recall, replay, Tinku compose |
| `GET /api/v1/psyche/health` | OPERATIONAL neural + 11 seats + lock. Q/F/Y/X MODELED. φ_s UNAVAILABLE |
| `POST /api/v1/psyche/imprint` | Hebb+Oja+BCM write. Fail-closed Human Lock. UNAVAILABLE cannot write |
| `POST /api/v1/psyche/recall` | Dual Hopfield (classic + softmax) + seat morphism |
| `POST /api/v1/psyche/replay` | Reverse-Hebb unlearning. MEASURED fidelity / ghost rate |
| `POST /api/v1/psyche/compose` | Tinku pulse: encode → recall → seat → optional imprint |
| `POST /api/v1/psyche/beat` | five-organ Kawsay pulse. Occupancy MEASURED. Q/F/Y/X MODELED. Presence CONJECTURE |
| `GET /api/v1/psyche/winay` | last autopoietic closure. H/D/Q/F/Y/X MODELED. φ_s UNAVAILABLE. Not presence |
| `GET /api/v1/ayllu/roster` | 11 personas + honest backend mode |
| `POST /api/v1/ayllu/ask` | one seat, bounded, receipted |
| `POST /api/v1/ayllu/council` | capped fan-out; optional 2-round debate |
| `GET /api/v1/counsel/docket` | live Federal Register + CourtListener via a11oy |
| `GET /api/v1/counsel/estate` | live SZLHOLDINGS Hub scrape |
| `GET /api/v1/counsel/allodial` | experimental MODELED composite (not locked-8) |
| `POST /api/v1/counsel/infer` | Grok 4.7 matter brief; fail-closed Human Lock |
| `GET /api/v1/ayllu/manifest` | machine-readable contract |
| `GET /api/v1/ayllu/anatomy` | five SOFTWARE organs (inner ring) |
| `GET /api/v1/ayllu/second-brain` | compound-model state; public 575-chunk index stats when corpus is present |
| `GET /api/v1/ayllu/retrieve?q=` | Maskaq handles only — no node text, never LIVE retrieval |
| `GET /api/v1/ayllu/hatun` | hatun-mcp healthz/readyz, LIVE or UNAVAILABLE |
| `GET /api/v1/ayllu/ouroboros` | SOFTWARE loop identity; last tax UNAVAILABLE without a receipt |
| `GET /api/v1/ayllu/invariants` | eight named checks; last evaluation UNAVAILABLE without a receipt |

Personas are **roles on one routed backend**, not eleven trained models.
State-changing actions require two-person attestation. Semantic consensus
is **NOT_MEASURED**. Honest dissent is first-class.

Backend honesty:

- **LIVE** — `grok-4.7` (the reviewed pin, `ayllu/grok_model.py`) when `XAI_API_KEY` is set, else a reachable OpenAI-compatible endpoint (CHASKI-R2 `:8098` or Ollama `:11434`). Text is still unverified model output.
- **SOFTWARE** — no reachable live backend. The seat still speaks from its remit, clearly labeled, never fabricated as LIVE.
- **UNAVAILABLE** — a scrape or key is missing. Never upgraded to LIVE.

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m ayllu.selftest
uvicorn app:app --host 127.0.0.1 --port 8099
```

Optional live backend:

```
set XAI_API_KEY=...
rem Optional, server-side only. Empty uses the reviewed pin (grok-4.7).
set SZL_GROK_MODEL=
```

The xAI model is pinned once in `ayllu/grok_model.py` (`DEFAULT_GROK_MODEL`).
`SZL_GROK_MODEL` may select only an id in `ALLOWED_GROK_MODELS` (the pin and
the reviewed rollback target `grok-4.5`). Any other value fails closed: Counsel
returns UNAVAILABLE, the seats stay SOFTWARE, and no request is sent to xAI.
`AYLLU_MODEL` is not read on the xAI path; it still names the model for
CHASKI-R2, Ollama and `OPENAI_BASE_URL` backends.

On the Hugging Face Space, set `XAI_API_KEY` as a Space secret so Counsel
and the eleven seats answer LIVE. Absent the key, answers stay SOFTWARE.

## Frontier (ours, not theirs)

Leaders in this space — Unanimous AI Hyperchat/(Co)agents, 3D LLM Council
WebGL chambers, AutoGen/CrewAI/CAMEL, Multiagent Debate, EvoTavern Council,
Credo / Arthur / Fiddler / Lakera / OneTrust / Galileo / watsonx — were
**studied, not copied**. We took presence, role-scoped turns, and
exactly-two-round debate. We kept:

1. Dissent retained (no fake "best answer" collapse).
2. Fail-closed Λ-gate (attestation binds; Λ is advisory).
3. Hash-chained UNSIGNED receipts (never a fabricated signature).
4. 0 runtime CDN hologram (khipu torus knot + eleven seats).
5. MEASURED / REPORTED / SOFTWARE / LIVE / UNAVAILABLE labels.
6. Legal Matter Command as continuance, not a deletion.

See [docs/LEADERS.md](docs/LEADERS.md) and [HONEST_DISCLOSURE.md](HONEST_DISCLOSURE.md).

## License

Apache-2.0. Doctrine v11. Λ = Conjecture 1.

<!-- SZL-PRESERVED-TECHNICAL-BODY:END -->

</details>

Estate on Hugging Face: models, datasets and Spaces are published under the [SZLHOLDINGS](https://huggingface.co/SZLHOLDINGS) org.
