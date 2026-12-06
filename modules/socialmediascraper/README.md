# SocialMediaScraper offline MCP commands for Nushell

Original MIT Nu commands that call an **already installed** [SocialMediaScraper](https://socialmediascraper.org/) Node stdio MCP client. This is a small shell integration, not another SDK, a new server or a hosted API. AI-assisted preparation and testing are disclosed. Native Ubuntu validation below has passed; the upstream PR/merge are separate from these runtime results.

## Prerequisites

Linux, Node>=20, Nu0.117.0 (the tested version; older Nu is not verified), and the trusted existing MCP client executable on PATH (or pass `--server-command /absolute/path/to/socialmediascraper-mcp`). Only Linux will be tested/supported by this integration version. No API key is accepted or required. Client archive0.1.1/protocol serverInfo0.1.0 and its dated197-operation catalog are the fixed target.

One actual installation route for the existing client is the [public vfox plugin](https://github.com/shisan12323/vfox-socialmediascraper-mcp/releases/tag/v0.1.2). Its own registry request is separate; use the explicit release URL, initialize vfox normally, and install version0.1.1. No assumption is made that any short-name index is available. This module does not install Node, vfox, a client or dependencies automatically.

## Load and use

From a checked-out copy of this directory:

```nu
use mod.nu *
socialmediascraper search "instagram profile" --limit 3
socialmediascraper inspect tiktok_profile
socialmediascraper preview tiktok_profile {handle: "synthetic_nu"} --idempotency-key nu-synthetic-example
```

These are synthetic inputs. Search returns an operation metadata record containing an `operations` table. Inspect returns the input schema and snapshot pricing. Preview returns a planned URL/body, snapshot estimate and `request_sent: false`; it is not a live provider response. Normal Nu pipelines work on the returned records:

```nu
socialmediascraper search --limit 5 | get operations | select operation_id method summary
socialmediascraper preview tiktok_profile {handle: "synthetic_nu"} --request-count 2 --max-total-usd "0.01"
```

Use [the 20 scenario guides](https://github.com/aistudio12/socialmediascraper-mcp/blob/724ae6103d7f12b5212e3e60ad5399f2b64fd36e/docs/skills/index.md) for more source-specific parameters and constraints. The module does not hardcode a second endpoint catalog or claim to synchronize the dated197 snapshot with today's provider API.

## Optional experimental nupm path installation

The direct `use mod.nu *` route above remains available. The current nupm project explicitly labels itself experimental and not intended for serious use. The following disposable review recipe packages **the same existing module bytes** for a normal local `nupm install --path`; it does not register a package, invent another SDK, install the Node client, or change any user profile. `0.0.0-local` is staging metadata only, not a released module version.

Start in a new review directory. Run these preparation commands as one separate Nu block, then wait for them to finish before the next block; Nu resolves `use` paths while parsing, so do not combine all three blocks into one script:

```nu
^git clone --filter=blob:none --no-checkout https://github.com/shisan12323/nu_scripts sms-nu-source
^git -C sms-nu-source checkout --detach 17db395f486083fba97e8d07c427a3f4c46dbe6a
^git clone --filter=blob:none --no-checkout https://github.com/nushell/nupm sms-nupm-source
^git -C sms-nupm-source checkout --detach 9a28419bf91aadc58999d83e0f6ef8d9dbfa7d9f
mkdir sms-nupm-staging
cp --recursive sms-nu-source/modules/socialmediascraper sms-nupm-staging/socialmediascraper
cp sms-nu-source/LICENSE sms-nupm-staging/socialmediascraper/LICENSE
{name: socialmediascraper, type: module, version: "0.0.0-local", description: "Local review of existing offline Nu module", license: MIT} | to nuon | save sms-nupm-staging/nupm.nuon
```

Review those pinned sources first. In the next Nu block, use a dedicated installation directory for this review session, rather than your normal package directory:

```nu
$env.NUPM_HOME = ($env.PWD | path join "socialmediascraper-nupm-home")
use ./sms-nupm-source/nupm
nupm install ./sms-nupm-staging --path --no-confirm
```

In a third block, after installation has completed, load the installed copy and call the already trusted local MCP executable:

```nu
use ./socialmediascraper-nupm-home/modules/socialmediascraper *
socialmediascraper search "profile" --limit 3
socialmediascraper preview tiktok_profile {handle: "synthetic_nupm"}
```

Pass `--server-command /absolute/path/to/your/trusted/client` if that existing executable is not on PATH. These calls return dated catalog metadata or a labelled synthetic request plan with `request_sent: false`, never real user data. Native nupm rejects a second installation without `--force`; preserve that guard rather than overwriting a reviewed copy by default.

[Actual public path-install verification](https://github.com/shisan12323/gh-socialmediascraper/actions/runs/47634930978), test source `7aca5607cb1ee7468564da72bc99629d6e00f90c`, passed on Ubuntu24.04 x86-64, Nu0.117.0 and Node22.23.5. It used the exact module commit and nupm commit above. All staged module bytes were preserved through native installation, and the existing18 Nu assertions passed against the **installed** relative-helper layout. Duplicate installation and a manifest missing its named module were rejected, installed source and an unrelated sentinel module remained intact, and only the test-owned installed copy was removed afterward. The entire installation/runtime phase ran nonroot with no external network interface, including Unicode and space-containing package paths. These are original assertions rerun after installation, not18 new product features or other-platform validation. The first attempt failed before installation because the Python test harness emitted JSON-style Unicode escapes into Nu source; the corrected run retained the same Unicode fixture and all assertions.

This nupm version has **no native uninstall command**. To remove this disposable example, review the path and remove only `./socialmediascraper-nupm-home/modules/socialmediascraper` that you created. Close the review Nu session to discard its temporary environment setting. Do not remove your real package directory, unrelated modules, shared caches or shell configuration. This manual scoped cleanup is not a package-manager uninstall claim. Registry inclusion and upstream PR merge remain unverified. The free MIT module still requires the separately installed client; [paid provider access](https://socialmediascraper.org/docs/) remains a separate disabled-by-default integration and is never enabled by this installation.

## Scope and costs

Only `search_operations`, `inspect_operation` and `preview_request` are exposed. The native Nu transport rejects `execute_request` before starting a client process. It launches the trusted executable through the standard Linux `env -i` utility, without evaluating a shell command, clears inherited provider credentials/Node preload settings, and explicitly sets paid execution off/process budget0. The handshake, JSON-RPC framing, sequential request/response coordination, bounded output stream and cleanup are implemented in `mcp-call.nu`; no JavaScript helper is bundled in this module. The existing installed Node MCP server remains an explicit prerequisite, unchanged. These experimental Nu job APIs are tested only in normal foreground commands; invoking this module inside `job spawn`/`par-each` is unsupported. It does not perform automatic pagination or retry.

The existing MIT adapter is free software. [Real social-data execution](https://socialmediascraper.org/docs/) is a separately paid provider service, disabled by default, requiring the operator's own account/key, prepaid access, opt-in, applicable price confirmation and a positive process budget. That optional action is not available through these Nu commands. Snapshot preview limits do not enforce an account-level billing cap. No key, credits or account is included.

Missing/unsupported runtime or executable, bad JSON, unsupported transport tools, unknown operations/parameters, malformed/oversized stdio output and15-second response timeout cause explicit failure. Node processes are cleaned up on success/failure. The native Nu transport expects the fixed client's protocol serverInfo0.1.0 and requires `request_sent: false` in the result. Shell/GUI host installation, other architectures/OSes and live paid-provider contracts are not claimed tested.

## Previous implementation test history

[Actual run47069745353](https://github.com/shisan12323/nu_scripts/actions/runs/47069745353), workflow sourceb6f75bf591674dc7a32632fab170920c935ae89b, passed on Ubuntu24.04amd64/Nu0.117.0/Node22.23.5. It ran the repository's native `toolkit check pr --and-exit`, all19 procedural Nu assertions against the real installed client and its original18 stdio assertions. These are separate suites, not a claim of37 distinct new cases. All13 original client source hashes, two immutable lock filenames/equality and eight dependency versions/license texts were also checked. The test-only client directory was cleaned; this is not a package-manager uninstall claim. The toolkit's `test` task is currently a placeholder; it is not substituted for these real logic checks. Source publication, toolkit checks, actual Nu/client runtime, upstream PR, merge and source/database storage remain distinct.

[Homepage](https://socialmediascraper.org/) · [Current provider docs](https://socialmediascraper.org/docs/)


The first attempt47067495691 stopped at a public npm idle timeout before module/toolkit/logic validation and remains historical evidence. The successful test harness explicitly pre-fetched the same11 official resources by SHA256 with bounded/no-retry curl, then installed the fixed client using offline npm. It did not change registry/proxy, skip integrity or modify the already-published vfox plugin. Only this disposable Linux environment and synthetic inputs were tested; no physical workstation, other OS/architecture, GUI client, current-provider contract or paid request was verified.

## Native Nu transport follow-up

The current follow-up replaces the module's custom CommonJS bridge with native Nu job messaging and lazy byte streams. It preserves the initialize-response → initialized-notification → tools/call ordering, validates the expected server identity, limits received bytes to4MiB and reply waits to15seconds, closes stdin on success and kills the background job on failure. It does not port or duplicate the existing MIT Node MCP server.

[Native Nu follow-up run47597270489](https://github.com/shisan12323/nu_scripts/actions/runs/47597270489), test-branch source16be5b17b86f0ce05eb6357a31c7b4ce04a27b8b, passed on Ubuntu24.04amd64/Nu0.117.0/Node22.23.5. It ran18 procedural Nu assertions against the unchanged real client, the original18 stdio assertions as a separate suite, and the upstream `toolkit check pr --and-exit` against this exact module candidate. These counts are not36 distinct new scenarios. Source/lock/dependency integrity was checked again.

Seven additional transport failure scenarios passed: wrong server identity, malformed JSON, output over4MiB, early exit, stalled response timeout, nonzero exit after a response, and an invalid `request_sent: true` result. Every fixture's process PID was absent after cleanup; environment sentinels were not inherited, paid execution remained off/budget0, no background jobs remained, and private transport directories plus the disposable client were removed. Private relay PIDs are checked against the current Nu parent PID and exact private status-file command line before signalling only that relay's direct children. Normal response waits are bounded to15seconds, with bounded cleanup afterward. No network namespace isolation, cancellation/GUI host behavior, other Nu versions, other OS/architectures or paid-provider execution is claimed tested.

Earlier follow-up runs preserved failures in Nu parsing, exit-status handling and malformed-response child cleanup. They were not successful versions; the current code includes the fixes exercised above. The earlier successful historical run in the previous section still describes the old CommonJS bridge only. The Node server remains unchanged; this follow-up changes only its Nu client-side transport.
