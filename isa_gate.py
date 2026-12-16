"""isa_gate.py — Zero-dependency Static Assembly Gate (ISA Gate) Auditor
Companion artifact to ZND-06:
  "Static Assembly Gates (ISA Gates) for Bit-Exact Reproducibility in Zero-FP C17 Libraries"
Author: R. Morbeck (Merun Labs, Brasilia, DF, Brazil) — MIT License

Supports both Windows MSVC (`dumpbin /disasm`) and GNU/LLVM (`objdump -d -M intel`).
Distinguishes true IEEE-754 arithmetic/conversion opcodes from Win64 ABI non-volatile
XMM spills (`movaps [rsp+..], xmm6..15`), while auditing FMA, DIV/IDIV, __chkstk, and EVEX.
"""
import re
import sys
from pathlib import Path

FP_ARITH_RE = re.compile(
    r'^\s*(v?(?:add|sub|mul|div|sqrt|rcp|rsqrt|max|min|comi|ucomi|cmp|round|fmadd\d*|fmsub\d*|fnmadd\d*|fnmsub\d*)(?:ss|sd|ps|pd)'
    r'|v?cvt[a-z0-9]*[sd]'
    r'|v?mov(?:ss|sd)'
    r'|f(?:ld|st|stp|add|sub|mul|div|com|comp|ild|istp))\b',
    re.I,
)
ABI_MOVAPS_RE = re.compile(r'^\s*v?mov[au]p[sd]\b', re.I)
FMA_RE = re.compile(r'^\s*v?f(n)?m(add|sub)\d+[ps][sd]\b', re.I)
DIV_RE = re.compile(r'^\s*(i?div)\b', re.I)
CHKSTK_RE = re.compile(r'__chkstk|___chkstk_ms', re.I)

OBJDUMP_SYM_RE = re.compile(r'^[0-9a-fA-F]+\s+<([^>]+)>:\s*$')
OBJDUMP_INSN_RE = re.compile(r'^\s*([0-9a-fA-F]+):\t([0-9a-fA-F ]+?)\t(.*)$')
DUMPBIN_INSN_RE = re.compile(r'^\s+([0-9a-fA-F]{16}):\s+(.+)$')

def parse_functions(text: str):
    """Yields (fn_name, list_of_(offset_int, hex_str, mnemonic_str)) for dumpbin or objdump."""
    if OBJDUMP_SYM_RE.search(text):
        cur_fn, insns = None, []
        for line in text.splitlines():
            m = OBJDUMP_SYM_RE.match(line)
            if m:
                if cur_fn and insns:
                    yield cur_fn, insns
                cur_fn, insns = m.group(1), []
            elif cur_fn:
                mi = OBJDUMP_INSN_RE.match(line)
                if mi:
                    insns.append((int(mi.group(1), 16), mi.group(2).strip(), mi.group(3).strip()))
        if cur_fn and insns:
            yield cur_fn, insns
        return

    # MSVC dumpbin /disasm format
    blocks = re.split(r'\r?\n(?=[A-Za-z_][A-Za-z0-9_@?]*:\s*\r?\n)', text)
    for blk in blocks:
        lines = blk.splitlines()
        if not lines or not lines[0].endswith(':'):
            continue
        fn = lines[0][:-1].strip()
        insns = []
        for line in lines[1:]:
            mi = DUMPBIN_INSN_RE.match(line)
            if mi:
                rest = mi.group(2)
                hex_part = rest[:18].strip()
                mnem_part = rest[18:].strip()
                insns.append((int(mi.group(1), 16), hex_part, mnem_part))
        if insns:
            yield fn, insns

def audit_file(path: Path, fail_on_block: bool = False) -> int:
    text = path.read_text(encoding='utf-8', errors='replace')
    print(f"=== ISA GATE AUDIT: {path.name} ===")
    print(f"{'Function':<28} | {'Ins':>4} | {'Bytes':>5} | {'FP':>2} | {'FMA':>3} | {'DIV':>3} | {'CHK':>3} | {'ABI':>3} | {'EVEX':>4} | {'Gate'}")
    blocked = 0
    for fn, insns in parse_functions(text):
        fp = abi = fma = div = chk = evex = 0
        for _, hx, mnem in insns:
            if hx.upper().startswith('62 '):
                evex += 1
            if FP_ARITH_RE.match(mnem):
                fp += 1
            elif ABI_MOVAPS_RE.match(mnem):
                abi += 1
            if FMA_RE.match(mnem):
                fma += 1
            if DIV_RE.match(mnem):
                div += 1
            if CHKSTK_RE.search(mnem):
                chk += 1
        est_bytes = (insns[-1][0] - insns[0][0]) + 4
        verdict = "PASS" if (fp == 0 and fma == 0 and div == 0 and chk == 0 and evex == 0) else "BLOCK"
        if verdict == "BLOCK":
            blocked += 1
        print(f"{fn:<28} | {len(insns):>4} | {est_bytes:>5} | {fp:>2} | {fma:>3} | {div:>3} | {chk:>3} | {abi:>3} | {evex:>4} | {verdict}")
    return 1 if (fail_on_block and blocked > 0) else 0

if __name__ == '__main__':
    args = sys.argv[1:]
    strict = '--strict' in args
    files = [Path(a) for a in args if a != '--strict']
    if not files:
        print("Usage: python isa_gate.py [--strict] <disasm.txt> [...]")
        sys.exit(2)
    rc = 0
    for f in files:
        rc |= audit_file(f, fail_on_block=strict)
    sys.exit(rc)
