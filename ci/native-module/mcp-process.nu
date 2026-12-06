# MIT: native Nu child-process status relay, never a second MCP implementation.
# stdout goes straight to the parent's pipe; only the numeric exit status is saved.
def main [server: string, status_file: string] {
    let code = try {
        let result = (^$server o> /dev/stdout e> /dev/null | complete)
        $result.exit_code
    } catch {|error|
        $error.exit_code? | default 1
    }
    $code | into string | save --force $status_file
    exit $code
}
