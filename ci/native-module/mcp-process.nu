# MIT: native Nu child-process status relay, never a second MCP implementation.
# stdout goes straight to the parent's pipe; only the numeric exit status is saved.
def main [server: string, status_file: string] {
    let code = try {
        ^$server o> /dev/stdout
        $env.LAST_EXIT_CODE
    } catch {|error|
        $error.exit_code? | default 1
    }
    $code | into string | save --force $status_file
    exit $code
}
