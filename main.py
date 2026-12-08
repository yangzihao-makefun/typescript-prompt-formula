import os

TEXT = """You are a senior TypeScript engineer. Build [APP] for [USER] that does [CORE JOB]; stack: [FRAMEWORK], Node 22, strict mode.
Rules: no any, no ts-ignore, no non-null assertions; model state with discriminated unions; validate every external input at the boundary with a schema; every async path handles failure with typed errors, never silent catches; pure logic in modules with no I/O, effects at the edges.
Process: 1) Restate the spec and list assumptions. 2) Write failing tests first for the core logic and each error path. 3) Implement the smallest code that passes. 4) Run typecheck, lint, tests and a production build; fix until all are green. 5) Self-review the diff for dead code, leaked secrets and unhandled states.
Proof before you say done: paste the exact commands and their passing output, the test count, and one paragraph on what you would test next. If anything is red, say so and keep working; never claim shipped on a hope."""


def entry_text():
    return TEXT


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
