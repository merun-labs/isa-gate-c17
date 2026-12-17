# isa-gate-c17

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Standard: ISO C17](https://img.shields.io/badge/Standard-ISO%20C17-00599C.svg)]()
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25294687.svg)](https://doi.org/10.5281/zenodo.25294687)

**Reproducible artifact for ZND-06 (`v1.2.0`):** *"Static Assembly Gates (ISA Gates) for Bit-Exact Reproducibility in Zero-FP C17 Libraries"* (R. Morbeck, Merun Labs, Brasília, DF, Brazil · [ORCID 0009-0009-8291-4263](https://orcid.org/0009-0009-8291-4263)).

## Overview (`v1.2.0` — Three-Compiler, Dual-ABI Audit)

Zero-dependency Python 3 auditor (`isa_gate.py v1.2`) inspecting compiled PE/COFF `.obj` (`MSVC dumpbin /disasm`) and ELF `.o` (`GNU/LLVM objdump -d -M intel`) per function across **six orthogonal classes** (`FP`, `FMA`, `DIV`, `__chkstk` + Linux inline `-fstack-clash-protection` probes, Win64 `ABI` `movaps` spills, and `EVEX`/`AVX-512` prefixes + `zmm`/`k` registers), with fail-closed `--strict` CI exit codes (`funcs == 0 -> rc = 1`), `--json` machine-readable output, and sub-3 ms audit telemetry.

*`v1.2.0` hardening:* Adds inline Linux stack-clash probe detection (`CHK=1` on `or QWORD PTR [rsp], 0x0`), `cvttsd2si`/`cvttss2si` FP-to-int fixture (`trap5_fp_to_int_cvtt`), verified `clean2_zero_div_mod97` magic constant (`2833792856ULL`, `65,536/65,536` exhaustive check), and archived bare-metal Linux audit ([`results/linux_demo_traps_gcc.json`](results/linux_demo_traps_gcc.json): `7` funcs, `3 PASS`, `4 BLOCK`, `0.50 ms`).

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
| `trap1_accidental_fp` | `7 FP · BLOCK` | `4 FP · BLOCK` | `14+ FP (SSE2 vec) · BLOCK` | Caught across all 3 (`0.50–2.45 ms`) |
| `trap2_hot_div` | `3 DIV · BLOCK` | `1 DIV · BLOCK` | `1 DIV · BLOCK` | Caught across all 3 |
| **`trap3_chkstk_4096`** | **`1 CHK · BLOCK`** | **`1 CHK · BLOCK`** | **`1 CHK · BLOCK`** | **Win64 `__chkstk` & Linux inline stack-clash caught in v1.2** |
| **`trap5_fp_to_int_cvtt`** | **`1 FP · BLOCK`** | **`1 FP · BLOCK`** | **`1 FP (3 ins / 12 B) · BLOCK`** | **New v1.2 FP-to-int `cvtt*` fixture** |
| **`clean2_zero_div_mod97`** | **`10 ABI, 2 EVEX · BLOCK`** | `0 EVEX · PASS*` | `0 EVEX · PASS*` | **Runtime-guarded MSVC `vpmullq` (`62h`) caught** |

## Papers & Bitcoin Blockchain Provenance

- **Bilingual Preprints (`v1.2`, `CC BY 4.0`):** [English (`EN`)](paper/ZND-06_Static_Assembly_ISA_Gates_ZeroFP_C17_EN.pdf) · [Português (`PT-BR`)](paper/ZND-06_Portoes_Estaticos_Assembly_ISA_Gates_PT-BR.pdf)
- **Prior-Art Anchoring (Bitcoin Block `#980410`):** Independent `.ots` OpenTimestamps proofs and RegistrarObra certificates archived in [`proof/registrarobra/`](proof/registrarobra/README.md) ([TX `1805b786…`](https://mempool.space/tx/1805b786c795e3be4f6c78ef1cd86e7b90c4c04162be86f6d902458f685c3748)).

## Methodology Note

*AI-Accelerated Research:* Conception, architecture, experimental hypotheses, engineering decisions, and full accountability belong to the human author (R. Morbeck, Merun Labs). AI coding and editorial assistants were used to accelerate drafting, typesetting, and bilingual editing; all disassembly audits were executed deterministically on real compilers and are independently reproducible with `make test` or `build_msvc.bat`.

## License

Code is released under the **MIT License** (`LICENSE`). Accompanying bilingual papers (`EN` and `PT-BR`) in `paper/` and on Zenodo are licensed under **CC BY 4.0**.
