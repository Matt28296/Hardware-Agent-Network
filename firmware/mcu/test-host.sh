#!/usr/bin/env bash
# One command: build and test every host-side firmware library in firmware/mcu/lib.
#   firmware/mcu/test-host.sh            build (strict warnings), run under ASan+UBSan, run optimised
#   firmware/mcu/test-host.sh --fuzz     also run a 20 s libFuzzer session (needs clang)
# Env: CC (default cc), CXX not used. Exits non-zero on any failure. Prints PASS or FAIL.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
cc="${CC:-cc}"
out="$here/build/host"
lib="$here/lib/chipfmt"
mc="$here/third_party/monocypher"
mkdir -p "$out"
echo "== toolchain: $($cc --version | head -1)"
warn=(-std=c11 -Wall -Wextra -Wpedantic -Wshadow -Wformat=2 -Wstrict-prototypes -Wmissing-prototypes -Wconversion -Werror)
inc=(-I"$lib/include" -I"$mc")

echo "== 1/4 library, strict warnings (-Werror)"
$cc "${warn[@]}" -O2 "${inc[@]}" -c "$lib/src/chipfmt.c" -o "$out/chipfmt.o"

echo "== 2/4 third-party (Monocypher, vendored, warnings not enforced)"
$cc -std=c99 -O2 -I"$mc" -c "$mc/monocypher.c" -o "$out/monocypher.o"
$cc -std=c99 -O2 -I"$mc" -c "$mc/monocypher-ed25519.c" -o "$out/monocypher-ed25519.o"

echo "== 3/4 tests under AddressSanitizer + UndefinedBehaviorSanitizer"
san=(-fsanitize=address,undefined -fno-sanitize-recover=all -fno-omit-frame-pointer -g -O1)
$cc -std=c11 -Wall -Wextra -Wpedantic -Wshadow -Werror "${san[@]}" "${inc[@]}" \
    "$lib/src/chipfmt.c" "$lib/test/test_chipfmt.c" "$mc/monocypher.c" "$mc/monocypher-ed25519.c" \
    -o "$out/test_chipfmt_san"
"$out/test_chipfmt_san" | tee "$out/test_san.log"
grep -q '^PASS:' "$out/test_san.log"

echo "== 4/4 tests, optimised build (catches optimiser-dependent behaviour)"
$cc -std=c11 -Wall -Wextra -Werror -O2 -DFUZZ_ITERS=100000 "${inc[@]}" \
    "$out/chipfmt.o" "$lib/test/test_chipfmt.c" "$out/monocypher.o" "$out/monocypher-ed25519.o" \
    -o "$out/test_chipfmt_opt"
"$out/test_chipfmt_opt" | tee "$out/test_opt.log"
grep -q '^PASS:' "$out/test_opt.log"

if [ "${1:-}" = "--fuzz" ]; then
  if clang -std=c11 -O1 -fsanitize=fuzzer,address,undefined "${inc[@]}" \
       "$lib/src/chipfmt.c" "$lib/fuzz/fuzz_parse.c" -o "$out/fuzz_parse" 2>/dev/null; then
    echo "== fuzz: libFuzzer 20 s"
    mkdir -p "$out/corpus"
    "$out/fuzz_parse" -max_total_time=20 -max_len=1100 "$out/corpus"
  else
    echo "== fuzz: SKIPPED, libFuzzer runtime not installed here (the deterministic mutation fuzz in step 3 and 4 still ran)"
  fi
fi
echo "PASS: firmware/mcu host tests ($($cc --version | head -1))"
