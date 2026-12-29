"""Reference CPython line events for one built-in example. No debugger code is imported."""
import contextlib
import sys
import types


def collect(limit):
    events = []

    def trace(frame, event, unused):
        if frame.f_code.co_filename != "main.py":
            return None
        if event == "line" and 0 < frame.f_lineno <= limit:
            events.append(frame.f_lineno)
            # Dense lock and queen samples exceed 500,000 individual CPython lines.
            if len(events) > 1_500_000:
                raise RuntimeError("Too many events in an example")
        return trace

    with open("main.py", encoding="utf-8") as source:
        code = compile(source.read(), "main.py", "exec")
    module = types.ModuleType("__main__")
    module.__file__ = "main.py"
    sys.modules["__main__"] = module
    sys.argv = ["main.py"]
    with open("sample.in", encoding="utf-8") as inp, open("sample.out", "w", encoding="utf-8", newline="\n") as out:
        with contextlib.redirect_stdout(out):
            sys.stdin = inp
            sys.settrace(trace)
            try:
                exec(code, module.__dict__)
            finally:
                sys.settrace(None)
    with open("lines.txt", "w", encoding="ascii") as report:
        report.write(" ".join(map(str, events)))


if __name__ == "__main__":
    collect(int(sys.argv[1]))
