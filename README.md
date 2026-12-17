# isa-gate-c17

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Standard: ISO C17](https://img.shields.io/badge/Standard-ISO%20C17-00599C.svg)]()
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25294687.svg)](https://doi.org/10.5281/zenodo.25294687)

**Reproducible artifact for ZND-06 (`v1.1`):** *"Static Assembly Gates (ISA Gates) for Bit-Exact Reproducibility in Zero-FP C17 Libraries"* (R. Morbeck, Merun Labs, Brasília, DF, Brazil · [ORCID 0009-0009-8291-4263](https://orcid.org/0009-0009-8291-4263)).

## Overview (`v1.1` — Three-Compiler, Dual-ABI Audit)

Zero-dependency Python 3 auditor (`isa_gate.py v1.1`) inspecting compiled PE/COFF `.obj` (`MSVC dumpbin /disasm`) and ELF `.o` (`GNU/LLVM objdump -d -M intel`) per function across **six orthogonal classes** (`FP`, `FMA`, `DIV`, `__chkstk`, Win64 `ABI` `movaps` spills, and `EVEX`/`AVX-512` prefixes + `zmm`/`k` registers), with `--strict` CI exit codes, `--json` machine-readable output, and sub-3 ms audit telemetry.

*`v1.1` fix:* Fixed `re.M` multiline symbol matching for `GNU objdump` ELF headers, hardened dual `EVEX` detection, and added full 3-compiler validation (`MSVC 19.50`, `GCC 13.3.0`, bare-metal `GCC 15.2.0`).

## Quick Reproduction

```bash
# Linux / macOS (GCC or Clang + GNU objdump)
make test
```
```bat
:: Windows (MSVC x64 Developer Command Prompt)
build_msvc.bat
```

## Three-Compiler Cross-ABI Audit Results (`demo_traps.c` + `ZND-11`)

| Function | `MSVC 19.50` (Win64) | `GCC 13.3.0` (SysV) | `GCC 15.2.0` (SysV Bare-Metal) | Finding |
| :--- | :---: | :---: | :---: | :--- |
| `clean1_zero_fp` | `64 ins · PASS` | `19 ins · PASS` | `19 ins · PASS` | Clean zero-FP across all 3 |
| `clean3_no_chkstk` | `107 ins · PASS` | `24 ins · PASS` | `25 ins · PASS` | Caller arena eliminates `__chkstk` |
| `cnj_mod97_branchless_4dig` | `25 ins / 100 B · PASS` | `30 ins / 99 B · PASS` | `29 ins / 96 B · PASS` | `0` DIV/FP/EVEX across all 3 |
| `trap1_accidental_fp` | `7 FP · BLOCK` | `3 FP · BLOCK` | `14 FP (SSE2 vec) · BLOCK` | Caught across all 3 (`0.44–2.45 ms`) |
| `trap2_hot_div` | `3 DIV · BLOCK` | `1 DIV · BLOCK` | `1 DIV · BLOCK` | Caught across all 3 |
| **`trap3_chkstk_4096`** | **`1 CHK · BLOCK`** | `0 CHK · PASS*` | `0 CHK · PASS*` | **Win64 vs. System V ABI divergence** |
| **`clean2_zero_div_mod97`** | **`10 ABI, 2 EVEX · BLOCK`** | `0 EVEX · PASS*` | `0 EVEX · PASS*` | **Silent MSVC `vpmullq` (`62h`) leakage** |

## Papers & Bitcoin Blockchain Provenance

- **Bilingual Preprints (`v1.1`, `CC BY 4.0`):** [English (`EN`)](paper/ZND-06_Static_Assembly_ISA_Gates_ZeroFP_C17_EN.pdf) · [Português (`PT-BR`)](paper/ZND-06_Portoes_Estaticos_Assembly_ISA_Gates_PT-BR.pdf)
- **Prior-Art Anchoring (Bitcoin Block `#980410`):** Independent `.ots` OpenTimestamps proofs and RegistrarObra certificates archived in [`proof/registrarobra/`](proof/registrarobra/README.md) ([TX `1805b786…`](https://mempool.space/tx/1805b786c795e3be4f6c78ef1cd86e7b90c4c04162be86f6d902458f685c3748)).

## Methodology Note

*AI-Accelerated Research:* Conception, architecture, experimental hypotheses, engineering decisions, and full accountability belong to the human author (R. Morbeck, Merun Labs). AI coding and editorial assistants were used to accelerate drafting, typesetting, and bilingual editing; all disassembly audits were executed deterministically on real compilers and are independently reproducible with `make test` or `build_msvc.bat`.

## License

Code is released under the **MIT License** (`LICENSE`). Accompanying bilingual papers (`EN` and `PT-BR`) in `paper/` and on Zenodo are licensed under **CC BY 4.0**.
