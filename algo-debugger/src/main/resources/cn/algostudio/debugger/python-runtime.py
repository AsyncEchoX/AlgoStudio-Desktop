"""Launch the saved script in this bundled CPython, optionally tracing its main thread."""
import os
import sys
import types


def _job_limit():
    """Apply the same Windows process and Job Object memory limits as studio-runtime.cpp."""
    import ctypes as c
    from ctypes.wintypes import BOOL, DWORD, HANDLE

    class Basic(c.Structure):
        _fields_ = [("per_process", c.c_int64), ("per_job", c.c_int64), ("flags", DWORD),
                    ("min_ws", c.c_size_t), ("max_ws", c.c_size_t), ("active", DWORD),
                    ("affinity", c.c_size_t), ("priority", DWORD), ("scheduling", DWORD)]

    class Extended(c.Structure):
        _fields_ = [("basic", Basic), ("io_counters", c.c_uint64 * 6),
                    ("process", c.c_size_t), ("job", c.c_size_t),
                    ("peak_process", c.c_size_t), ("peak_job", c.c_size_t)]

    system = c.WinDLL("kernel32", use_last_error=True)
    system.CreateJobObjectW.argtypes = (c.c_void_p, c.c_wchar_p)
    system.CreateJobObjectW.restype = HANDLE
    system.GetCurrentProcess.restype = HANDLE
    system.SetInformationJobObject.argtypes = (HANDLE, c.c_int, c.c_void_p, DWORD)
    system.SetInformationJobObject.restype = BOOL
    system.AssignProcessToJobObject.argtypes = (HANDLE, HANDLE)
    system.AssignProcessToJobObject.restype = BOOL
    system.SetErrorMode(0x8003)
    limits = Extended()
    # KILL_ON_JOB_CLOSE | JOB_MEMORY | PROCESS_MEMORY
    limits.basic.flags = 0x2000 | 0x200 | 0x100
    limits.process = limits.job = 256 * 1024 * 1024
    job = system.CreateJobObjectW(None, None)
    if not (job and system.SetInformationJobObject(job, 9, c.byref(limits), c.sizeof(limits))
            and system.AssignProcessToJobObject(job, system.GetCurrentProcess())):
        os._exit(0x0A510123)
    # The OS closes this non-inheritable handle when the interpreter exits.


def _location(kind, line, column):
    try:
        with open("studio.location", "x", encoding="ascii") as file:
            file.write(f"{kind} {line} {column}")
    except OSError:
        pass


def _start():
    _job_limit()
    trace = _Trace() if sys.argv[1] == "debug" else None
    script = "main.py"
    sys.argv = [script]
    runtime = sys.modules["__main__"]  # Keep the launcher alive while replacing the script's module.
    program = types.ModuleType("__main__")
    program.__file__ = script
    sys.modules["__main__"] = program
    with open(script, encoding="utf-8") as file:
        source = file.read()
    try:
        code = compile(source, script, "exec", dont_inherit=True)
    except SyntaxError as error:
        before = (error.text or "")[:max(0, (error.offset or 1) - 1)]
        col = len(before.encode("utf-16-le", "surrogatepass")) // 2 + 1
        _location("S", error.lineno or 0, col)
        error.__traceback__ = None
        sys.excepthook(type(error), error, None)
        return 1
    try:
        if trace:
            sys.settrace(trace.events)
        exec(code, program.__dict__)
    except SystemExit:
        raise
    except BaseException as error:
        sys.settrace(None)
        # The innermost student line can be a call into a standard-library function.
        tb = error.__traceback__.tb_next
        student = None
        current = tb
        while current:
            if current.tb_frame.f_code.co_filename == script:
                student = current
            current = current.tb_next
        if student:
            _location("R", student.tb_lineno, 1)
            if trace:
                trace.pause(student.tb_frame, b"X", student.tb_lineno, _name(type(error)))
        error.__traceback__ = tb
        sys.excepthook(type(error), error, tb)
        return 1
    finally:
        sys.settrace(None)
    return 0


if __name__ == "__main__":
    raise SystemExit(_start())
