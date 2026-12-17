/* demo_traps.c — Representative C17 clean vs. trap kernels for ZND-06 Static ISA Gate
 * Author: R. Morbeck (Merun Labs, Brasilia, DF, Brazil) — MIT License
 */
#include <stdint.h>
#include <stddef.h>

#ifdef _MSC_VER
  #define NOINLINE __declspec(noinline)
#else
  #define NOINLINE __attribute__((noinline))
#endif

/* Trap 1: Accidental floating-point literal (0.5 instead of >> 1) */
NOINLINE uint32_t trap1_accidental_fp(const uint32_t *a, size_t n) {
    uint32_t acc = 0;
    for (size_t i = 0; i < n; ++i) acc += (uint32_t)(a[i] * 0.5);
    return acc;
}

NOINLINE uint32_t clean1_zero_fp(const uint32_t *a, size_t n) {
    uint32_t acc = 0;
    for (size_t i = 0; i < n; ++i) acc += (a[i] >> 1);
    return acc;
}

/* Trap 2: Hardware DIV in hot loop when divisor is runtime parameter */
NOINLINE uint32_t trap2_hot_div(const uint32_t *a, size_t n, uint32_t mod) {
    uint32_t acc = 0;
    for (size_t i = 0; i < n; ++i) acc += a[i] % mod;
    return acc;
}

/* Trap 3: 4096-byte local stack array triggers silent Windows x64 __chkstk probe */
NOINLINE uint32_t trap3_chkstk_4096(uint32_t seed) {
    uint32_t buf[1024];
    for (int i = 0; i < 1024; ++i) buf[i] = seed ^ (uint32_t)i;
    uint32_t s = 0;
    for (int i = 0; i < 1024; ++i) s += buf[i];
    return s;
}

/* Clean 3: Caller-owned arena avoids stack probing completely */
NOINLINE uint32_t clean3_no_chkstk(uint32_t *arena, size_t n, uint32_t seed) {
    for (size_t i = 0; i < n; ++i) arena[i] = seed ^ (uint32_t)i;
    uint32_t s = 0;
    for (size_t i = 0; i < n; ++i) s += arena[i];
    return s;
}

/* Trap 4 (Compiler Surprise): 64-bit exact Barrett/reciprocal mod 97 (ceil(2^38 / 97) = 2833792856)
 * Exact for all x in [0, 65535]; can trigger guarded EVEX vpmullq on MSVC 19.50 /O2 */
NOINLINE uint32_t clean2_zero_div_mod97(const uint32_t *a, size_t n) {
    uint32_t acc = 0;
    for (size_t i = 0; i < n; ++i) {
        uint32_t x = a[i] & 0xFFFFu;
        uint32_t q = (uint32_t)(((uint64_t)x * 2833792856ULL) >> 38);
        acc += x - q * 97u;
    }
    return acc;
}

/* Trap 5: FP-to-integer truncation conversion (cvttsd2si) caught by ISA Gate v1.2 */
NOINLINE int32_t trap5_fp_to_int_cvtt(double x) {
    return (int32_t)x;
}
