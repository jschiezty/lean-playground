"""Read end-of-line tactic states from the pinned Lean language server."""
import json
import subprocess


def line_goals(root, files):
    with subprocess.Popen(["lake", "serve"], cwd=root, stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE) as server:
        def send(message):
            payload = json.dumps({"jsonrpc": "2.0", **message}).encode()
            server.stdin.write(f"Content-Length: {len(payload)}\r\n\r\n".encode() + payload)
            server.stdin.flush()

        def notify(method, params):
            send({"method": method, "params": params})

        request_number = 0

        def request(method, params):
            nonlocal request_number
            request_number += 1
            send({"id": request_number, "method": method, "params": params})
            while True:
                headers = {}
                while True:
                    line = server.stdout.readline()
                    if not line:
                        raise RuntimeError(f"Lean server stopped during {method}")
                    if not line.strip():
                        break
                    key, value = line.decode().split(":", 1)
                    headers[key.lower()] = value.strip()
                reply = json.loads(server.stdout.read(int(headers["content-length"])))
                if "method" in reply:
                    if "id" in reply:
                        send({"id": reply["id"], "result": None})
                    continue
                if reply.get("id") == request_number:
                    if "error" in reply:
                        raise RuntimeError(f"{method}: {reply['error']}")
                    return reply["result"]

        try:
            request("initialize", {"processId": None, "rootUri": root.as_uri(), "capabilities": {}})
            notify("initialized", {})
            results = {}
            for key, path in files.items():
                uri = path.as_uri()
                code = path.read_text()
                document = {"uri": uri}
                notify("textDocument/didOpen", {"textDocument": {
                    **document, "languageId": "lean4", "version": 1, "text": code}})
                request("textDocument/waitForDiagnostics", {"uri": uri, "version": 1})
                states = []
                for index, line in enumerate(code.splitlines()):
                    position = {"line": index, "character": len(line.encode("utf-16-le")) // 2}
                    state = request("$/lean/plainGoal", {"textDocument": document, "position": position})
                    states.append(state)
                    if line.endswith(":= by") and not (state and state["goals"]):
                        raise RuntimeError(f"Missing open goal in {key} at line {index + 1}: {state}")
                    if line.startswith("  ") and (state is None or state["goals"]):
                        raise RuntimeError(f"Expected closed goal in {key} at line {index + 1}: {state}")
                results[key] = states
                notify("textDocument/didClose", {"textDocument": document})
            request("shutdown", None)
            notify("exit", None)
            return results
        finally:
            server.stdin.close()
            if server.poll() is None:
                server.terminate()
