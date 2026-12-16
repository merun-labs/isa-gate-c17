# isa-gate-c17

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-3776AB.svg)]()
<!-- Replace with your Zenodo DOI badge after upload:
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)
-->

**Reproducible artifact for ZND-06:** *"Static Assembly Gates (ISA Gates) for Bit-Exact Reproducibility in Zero-FP C17 Libraries"* (R. Morbeck, Merun Labs, Brasília, DF, Brazil).

## Overview

A zero-dependency static binary auditor (`isa_gate.py`) inspecting compiled `.obj` (MSVC `dumpbin /disasm`) and ELF `.o` (GNU/LLVM `objdump -d -M intel`) files per function across six classes:
- **`FP`** — true IEEE-754 arithmetic, conversions, and scalar FP loads/stores (`addsd`, `mulsd`, `cvtsi2sd`, `movsd`, x87);
- **`FMA`** — fused multiply-add contractions (`vfmadd*`);
- **`DIV`** — hardware integer division (`div`, `idiv`);
- **`CHK`** — implicit stack guard-page probes (`__chkstk`);
- **`ABI`** — Win64 non-volatile `XMM6..15` register spills (`movaps [rsp+..]`, tracked transparently without falsely tripping `FP`);
- **`EVEX`** — unexpected AVX-512 `0x62`-prefixed instructions emitted without explicit arch flags.

Pass `--strict` in CI to fail builds (`exit code 1`) on any blocked symbol.

## Quick Reproduction

### Linux / macOS (GCC or Clang)
```bash
make test
```

### Windows (MSVC x64 Developer Command Prompt)
```bat
build_msvc.bat
```

## Reference Output (`MSVC 18 x64 /O2`, zero `/arch:AVX512`)

| Function Symbol | Insns | Bytes | FP | FMA | DIV | CHK | ABI / EVEX | Gate |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `clean1_zero_fp` | 64 | 228 | 0 | 0 | 0 | 0 | 0 / 0 | **PASS** |
| `clean3_no_chkstk` | 107 | 426 | 0 | 0 | 0 | 0 | 0 / 0 | **PASS** |
| `trap1_accidental_fp` | 37 | 147 | **7** | 0 | 0 | 0 | 0 / 0 | **BLOCK** |
| `trap2_hot_div` | 36 | 119 | 0 | 0 | **3** | 0 | 0 / 0 | **BLOCK** |
| `trap3_chkstk_4096` | 64 | 284 | 0 | 0 | 0 | **1** | 0 / 0 | **BLOCK** |
| `clean2_zero_div_mod97` | 124 | 530 | 0 | 0 | 0 | 0 | 10 / **2** | **BLOCK (EVEX)** |

## Papers & Bitcoin Blockchain Provenance

- **Bilingual Preprints (`CC BY 4.0`):** [English (`EN`)](paper/ZND-06_Static_Assembly_ISA_Gates_ZeroFP_C17_EN.pdf) · [Português (`PT-BR`)](paper/ZND-06_Portoes_Estaticos_Assembly_ISA_Gates_PT-BR.pdf)
- **Prior-Art Anchoring (Bitcoin Block `#980410`):** Independent cryptographic timestamps (`.ots` OpenTimestamps proofs + RegistrarObra certificates in 8 languages for the papers and English for the `v1.0.0` source snapshot) are included in [`proof/registrarobra/`](proof/registrarobra/README.md) ([TX `1805b786…`](https://mempool.space/tx/1805b786c795e3be4f6c78ef1cd86e7b90c4c04162be86f6d902458f685c3748)).

## Methodology Note

*AI-Accelerated Research:* Conception, architecture, experimental hypotheses, engineering decisions, and full accountability belong to the human author (R. Morbeck, Merun Labs). AI coding and editorial assistants were used to accelerate drafting, typesetting, and bilingual editing; all disassemblies and ISA gate audits were executed deterministically on real compiler outputs and are independently reproducible with `make test` or `build_msvc.bat`.

## License

Code is released under the **MIT License** (`LICENSE`). Accompanying bilingual papers (`EN` and `PT-BR`) in `paper/` and on Zenodo are licensed under **CC BY 4.0**.
