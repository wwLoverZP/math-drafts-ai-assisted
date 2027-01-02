# Exploratory Mathematical Drafts (AI-Assisted, Unreviewed)

> **Aviso importante / Important Notice:**
> Estes documentos são **rascunhos exploratórios gerados com assistência intensiva de modelos de IA** (ChatGPT / OpenAI Codex, Claude, Gemini e Google Antigravity). **Nenhum deles passou por revisão por pares nem por verificação independente de um especialista humano.**
>
> Sou estudante de graduação em Engenharia de Produção (1º período), não sou matemático, e ainda não verifiquei de forma independente todas as demonstrações. Compilações em LaTeX, scripts em Python e checagens entre IAs **não equivalem** a validação matemática independente.
>
> Os manuscritos principais e CollisionBound.pdf trazem aviso na página 1; as mesmas ressalvas valem para os suplementos. Este repositório existe exclusivamente para **transparência e busca de críticas, apontamento de erros, lacunas lógicas ou referências anteriores**.

---

## English Notice

These manuscripts are **unreviewed exploratory drafts developed with extensive assistance from AI tools** (ChatGPT / OpenAI Codex, Claude, Gemini, and Google Antigravity). None of these tools is listed as an author.

I am a first-semester undergraduate student in Production Engineering, not a mathematician. **The author has not yet independently verified all proofs. No human expert has reviewed this work. Results should be treated as unconfirmed. Corrections and prior references are welcome.**

Automated LaTeX builds, Python scripts, and cross-checks between AI models do **not** constitute mathematical validation. The main manuscripts and CollisionBound.pdf carry a page-1 notice; the same limitations apply to supplementary materials.

---

## Reading guide / Guia de leitura

The four studies address different identification questions. Their hypotheses, sample counts and version numbers should not be transferred between manuscripts.

- [MS01](01_MS01/): How many point observations distinguish two unordered Li-type survival channels, and how stable is parameter recovery on the stated box and time window?
- [MS02](02_MS02/): Which active channels can be identified from na exact initial survival curve, and how can they be reconstructed? Its depth bound is algebraic, not a finite-sampling or noise-robustness guarantee.
- [MS03](03_MS03_V55/): How many fixed observation times preserve the worst-case continuous-time uncertainty diameter under bounded observation error?
- [Latent activation](04_ATIVACAO_LATENTE/): Can a survival curve identify the order-statistic rule in a fixed-order latente activation model under its stated count-distribution and ordering conditions?

MS01 v5 and the separately published MS01 v1.0.0 expansion use different version series. The MS02 circulation ZIP here has 11 references.

A interpretação física e as aplicações experimentais exigem validação independente. Os estudos têm hipóteses e critérios próprios.

Physical interpretation and experimental applications require independent validation.

## Contents (Files in This Repository)

- [MS01 v1.0.0](01_MS01/ms01-recuperacao-dois-canais/MS01-v1.0.0/README.md) - Synthetic two-channel recovery study, reproducibility guide and verification software. [Download MS01 v1.0.0](01_MS01/MS01-v1.0.0.zip) · [SHA-256](01_MS01/MS01-v1.0.0.zip.sha256) · [Licenses for this edition](01_MS01/ms01-recuperacao-dois-canais/MS01-v1.0.0/README.md#termos).
- `MS01.pdf` (29 pp.) and `MS01_PUBLICACAO.zip` — Draft PDF, supplement PDF, LaTeX sources, and lightweight scripts (< 1 MB).
- `MS02.pdf` (12 pp.) and `MS02_PUBLICACAO.zip` — Draft PDF, LaTeX sources, and Python check script (< 1 MB).
- `MS03.pdf` (68 pp.) and `CollisionBound.pdf` (10 pp.) — Draft PDFs only. *(Note: "V55" in local folder names is merely an internal iteration counter, not a peer-reviewed version. The full computational supplement archive is ~10.3 GB, exceeds GitHub file size limits, and is not hosted here.)*
- `manuscript.pdf` (26 pp.) and `ATIVACAO_LATENTE_PUBLICACAO.zip` — Latent Activation draft PDF, LaTeX sources, and lightweight scripts (< 1 MB).

### SHA-256 Checksums (2026-12-25)

| File | SHA-256 |
|---|---|
| `MS01.pdf` | `660613fa7f225e26575d7d6a254fd1262988ca6078cdad367a161c143d24291f` |
| `MS01_PUBLICACAO.zip` | `e44a853da83b1099e7fc72ebf631732bfa888a8c59bbc1c3ca307f37fa5adf39` |
| `MS02.pdf` | `18666050a102f4233c5da500a21c0e7fd62515d155a2861eb03840839f7c8710` |
| `MS02_PUBLICACAO.zip` | `df5c825406193f476f7d55b5f1ede1b3124a87d0748fcfc12b00038770bc7c77` |
| `MS03.pdf` | `c1619d149d8ee985f9665aae14257a772e20a2f2c6b716dc327d3d1611e88d0f` |
| `CollisionBound.pdf` | `4f45d9c2382fdff75981b55d5f0f95ab76917e3f9fb005e666d7df0045cb95b0` |
| `manuscript.pdf` | `d53635a25fb788cc692c8f86febd01fe2bd5e3f57c7ebaf37b9e38a041e0cea9` |
| `ATIVACAO_LATENTE_PUBLICACAO.zip` | `d33e0c960d82e1b1086d7fe173ae5e466b34f624a7cef93703171bf6d907e689` |

## Feedback

If you spot mathematical errors, missing hypotheses, invalid steps, or prior literature that already covers or refutes any part of these drafts, please open an Issue in this repository.

## MS02: 20-reference draft / Rascunho com 20 referências

A separate 13-page draft is provided for critical feedback. It incorporates bibliographic additions and scope clarifications, remains unreviewed by a human expert, and is not mathematically validated. Automated builds and AI checks do not establish correctness.

Este rascunho separado permanece não revisado por especialista humano e não validado. Compilações e checagens por IA não estabelecem a correção.

The earlier 11-reference circulation files `MS02.pdf` and `MS02_PUBLICACAO.zip` remain unchanged. The new ZIP contains the PDF and six source files; it does not include the earlier check script.

[20-reference PDF](02_MS02/MS02_20refs_unreviewed.pdf) | [PDF and sources ZIP](02_MS02/MS02_20refs_unreviewed.zip)

SHA-256 PDF: `44b5b4a343e978752f16cf01b114dfa61b77d4aa11a7b8bc4f977a5093a35111`

SHA-256 ZIP: `63a548bd2fd6410c71aa296b047bd01035d93dc38fc67604578466c452903713`
