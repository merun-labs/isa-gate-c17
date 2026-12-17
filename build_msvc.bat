@echo off
cl /nologo /O2 /std:c17 /W4 /WX /c demo_traps.c /Fo:demo_traps.obj
if errorlevel 1 exit /b 1
dumpbin /disasm demo_traps.obj > demo_traps.disasm.txt
python isa_gate.py --json demo_traps.report.json demo_traps.disasm.txt
