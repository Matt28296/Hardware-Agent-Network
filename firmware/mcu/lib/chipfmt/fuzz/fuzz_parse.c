/* libFuzzer harness for chipfmt (REQ-204: fuzzed chips). Built by test-host.sh --fuzz with clang. */
#include <stddef.h>
#include <stdint.h>

#include "chipfmt.h"

int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size)
{
    chipfmt_chip c;
    const uint8_t *r, *lab, *nd;
    size_t rl, ll, ndl;
    if (chipfmt_parse(data, size, &c) == CHIPFMT_OK) {
        (void)chipfmt_required_caps(&c);
        (void)chipfmt_features(&c, CHIPFMT_TRUST_UNSIGNED);
        (void)chipfmt_features(&c, CHIPFMT_TRUST_OWNER);
    }
    if (chipfmt_ndef_extract(data, size, &r, &rl, &lab, &ll) == CHIPFMT_OK) {
        if (chipfmt_parse(r, rl, &c) == CHIPFMT_OK) (void)chipfmt_label_matches(&c, lab, ll);
    }
    (void)chipfmt_t2_unwrap(data, size, &nd, &ndl);
    return 0;
}
