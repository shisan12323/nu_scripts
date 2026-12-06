use std/assert
# Test-only echo peer; production transport must remain Nushell, not embedded JS.
let peer = 'const r=require("node:readline").createInterface({input:process.stdin});r.on("line",l=>{let v=JSON.parse(l);console.log(JSON.stringify({id:v.id,result:v.method}));});'
let worker = job spawn {
    generate {|state|
        let message = job recv --tag 6101 --timeout 5sec
        if $message == null { return {} }
        {out: ($message | to json --raw), next: 0}
    } 0 | to text | ^node -e $peer | lines | each {|line|
        ($line | from json) | job send 0 --tag 6102
    } | ignore
}
try {
    {id: 1, method: "initialize"} | job send $worker --tag 6101
    assert equal (job recv --tag 6102 --timeout 5sec) {id: 1, result: "initialize"}
    # This is sent only after observing the first response, not pre-batched.
    {id: 2, method: "tools/call"} | job send $worker --tag 6101
    assert equal (job recv --tag 6102 --timeout 5sec) {id: 2, result: "tools/call"}
    null | job send $worker --tag 6101
    print "NU_DUPLEX_SEQUENTIAL_PROBE_OK"
} catch {|err|
    try {job kill $worker}
    error make --unspanned {msg: $err.msg}
}
