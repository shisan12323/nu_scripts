use std/assert
use native-module/mcp-call.nu call-offline
let root = $env.RUNNER_TEMP | path join "nu-peers"
let success = $root | path join "success"
let response = (with-env {SMS_TEST_SECRET_SENTINEL: "synthetic-marker-not-a-secret", SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS: "true", SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD: "99"} {call-offline $success "search_operations" "{}"})
assert equal $response {ok: true, request_sent: false}
for mode in [wrong-server bad-json oversized early-exit stall nonzero-exit sent-true] {
    let peer = $root | path join $mode
    let failed = try {call-offline $peer "search_operations" "{}" | ignore; false} catch {true}
    assert $failed $"Expected failure for ($mode)"
    sleep 100ms
    let pid = open --raw ($peer + ".pid") | into int
    assert equal (ps | where pid == $pid | length) 0
    print $"NU_TRANSPORT_NEGATIVE_CLEANUP_OK ($mode)"
}
assert equal (job list | length) 0
print "NU_TRANSPORT_ENV_SEQUENCE_7_FAILURES_CLEANUP_OK"
