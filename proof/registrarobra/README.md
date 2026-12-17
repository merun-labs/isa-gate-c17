# Bitcoin Blockchain Provenance (RegistrarObra)

This directory contains independent prior-art proofs anchored in the **Bitcoin mainnet** via [RegistrarObra](https://registrarobra.com.br) (OpenTimestamps / Merkle root anchoring) for **`isa-gate-c17` (`ZND-06`)**.

## Bitcoin Mainnet Anchor Summary

| Field | Value |
| :--- | :--- |
| **Bitcoin Block** | `#980410` |
| **Block Timestamp** | `2026-12-16 12:44:03 UTC` (`16/12/2026 09:44:03 BRT`) |
| **Block Hash** | `00000000000000000001672edf01909c189208998fb4ec8cf4775ebdd2a46cfc` |
| **Bitcoin Transaction (TXID)** | [`1805b786c795e3be4f6c78ef1cd86e7b90c4c04162be86f6d902458f685c3748`](https://mempool.space/tx/1805b786c795e3be4f6c78ef1cd86e7b90c4c04162be86f6d902458f685c3748) |
| **Declared Author / Holder** | `R. Morbeck` (`Merun Labs Ltda · CNPJ 42.879.955/0001-00`) |

## Anchored Artifacts

| Artifact | SHA-256 | Certificates | OpenTimestamps Proof |
| :--- | :--- | :--- | :--- |
| [`paper/ZND-06_Static_Assembly_ISA_Gates_ZeroFP_C17_EN.pdf`](../../paper/ZND-06_Static_Assembly_ISA_Gates_ZeroFP_C17_EN.pdf) | `96ec84ad89741d15860897871d02da050c44d4b66143d3a43665e1b330aff735` | [`paper-en/`](paper-en/) (8 languages: `pt-BR`, `en`, `es`, `fr`, `it`, `de`, `zh-CN`, `ja`) | [`ots/prova-blockchain-arquivo-2CB6E9E7.ots`](ots/prova-blockchain-arquivo-2CB6E9E7.ots) |
| [`paper/ZND-06_Portoes_Estaticos_Assembly_ISA_Gates_PT-BR.pdf`](../../paper/ZND-06_Portoes_Estaticos_Assembly_ISA_Gates_PT-BR.pdf) | `fb780dd931a0f6e681cb559819b6fd6240997d8f037b3fc0f0a033e8de0674f2` | [`paper-pt-br/`](paper-pt-br/) (8 languages: `pt-BR`, `en`, `es`, `fr`, `it`, `de`, `zh-CN`, `ja`) | [`ots/prova-blockchain-arquivo-582EC378.ots`](ots/prova-blockchain-arquivo-582EC378.ots) |
| `isa-gate-c17-v1.0.0-src.zip` *(clean source archive of commit `601344c495832946e39e284af04aa98fc758d389`)* | `88c39063b3963ad1abccde4b78ba58f0bd7616c87ea6076a155981e0bacdf44d` | [`source-v1.0.0/`](source-v1.0.0/) (`en`) | [`ots/prova-blockchain-arquivo-C497E697.ots`](ots/prova-blockchain-arquivo-C497E697.ots) |

## Independent Verification (Zero Third-Party Trust Required)

### 1. Verify Paper SHA-256 Hashes
```bash
sha256sum paper/ZND-06_Static_Assembly_ISA_Gates_ZeroFP_C17_EN.pdf \
          paper/ZND-06_Portoes_Estaticos_Assembly_ISA_Gates_PT-BR.pdf
```

### 2. Verify Independently via OpenTimestamps (`ots`)
```bash
# Requires opentimestamps-client (`pip install opentimestamps-client`)
ots verify proof/registrarobra/ots/prova-blockchain-arquivo-2CB6E9E7.ots \
           -f /tmp/v10_anchored.pdf  # extract v1.0 via: git show fe9980f:paper/ZND-06_Static_Assembly_ISA_Gates_ZeroFP_C17_EN.pdf

ots verify proof/registrarobra/ots/prova-blockchain-arquivo-582EC378.ots \
           -f /tmp/v10_anchored.pdf  # extract v1.0 via: git show fe9980f:paper/ZND-06_Portoes_Estaticos_Assembly_ISA_Gates_PT-BR.pdf
```

### 3. Verify Online
- **Bitcoin Explorer:** https://mempool.space/tx/1805b786c795e3be4f6c78ef1cd86e7b90c4c04162be86f6d902458f685c3748
- **RegistrarObra Public Portal:**
  - Paper EN: https://registrarobra.com.br/verificar?hash=96ec84ad89741d15860897871d02da050c44d4b66143d3a43665e1b330aff735
  - Paper PT-BR: https://registrarobra.com.br/verificar?hash=fb780dd931a0f6e681cb559819b6fd6240997d8f037b3fc0f0a033e8de0674f2
  - Source `v1.0.0`: https://registrarobra.com.br/verificar?hash=88c39063b3963ad1abccde4b78ba58f0bd7616c87ea6076a155981e0bacdf44d

> **Version Provenance Note (`v1.0` Anchor vs. `v1.2` PDFs):** The SHA-256 digests and OpenTimestamps (`.ots`) proofs in this directory anchor the **initial `v1.0` release** prior to subsequent `v1.1`/`v1.2` academic revisions. To verify the `.ots` proofs against the exact anchored `v1.0` bytes, extract the `v1.0` file via `git show fe9980f:paper/<file>.pdf > /tmp/v10.pdf` (when present in repository history) or use the original `v1.0` Zenodo archival zip rather than passing the revised `v1.2` PDF in `paper/`.
