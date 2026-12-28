"""Main-thread trace hook. Only line events in main.py can stop execution."""
import array
import collections
import itertools
import os
import sys
import types

_MAX_VALUES = 768
_MAX_ITEMS = 96
_MAX_OBJECTS = 96
_MAX_FIELDS = 24
_MAX_FRAMES = 32
_BLOCKED = (types.FunctionType, types.BuiltinFunctionType, types.ModuleType,
            types.MethodType, types.MethodDescriptorType, type)
_SEQUENCES = (list, tuple, range, bytes, bytearray, array.array, collections.deque)
_MAPS = (dict, collections.defaultdict, collections.Counter, collections.OrderedDict)


def _exact(cls, choices):
    # Identity checks avoid calling a custom metaclass's __eq__ or __hash__.
    return any(cls is candidate for candidate in choices)


def _name(cls):
    return type.__dict__["__name__"].__get__(cls)[:128]


def _fields(value):
    """Read stored fields, without using the student's property getters or repr."""
    cls = type(value)
    for base in type.__dict__["__mro__"].__get__(cls):
        namespace = type.__dict__["__dict__"].__get__(base)
        storage = namespace.get("__dict__")
        if type(storage) is types.GetSetDescriptorType:
            attrs = storage.__get__(value)
            if type(attrs) is dict:
                yield from attrs.items()
        for key, slot in namespace.items():
            if type(slot) is types.MemberDescriptorType and not key.startswith("__"):
                try:
                    yield key, slot.__get__(value)
                except AttributeError:
                    pass


class _Snapshot:
    def __init__(self, trace, frame, line):
        self.trace = trace
        self.depth = 0
        self.count = 0
        self.truncated = False
        self.thread = "主线程"
        self.frames = []
        self.objects = {}
        self.visible = {}
        self.pending = collections.deque()
        while frame:
            if frame.f_code.co_filename == "main.py":
                self.depth += 1
                if self.depth <= _MAX_FRAMES:
                    method = frame.f_code.co_qualname
                    if method != "<module>":
                        method += "()"
                    local = self.fields(frame.f_locals.items())
                    self.frames.append((method, line or frame.f_lineno, local))
                    line = 0
                else:
                    self.truncated = True
            frame = frame.f_back
        # Breadth first keeps roots and aliases visible even for deep and cyclic structures.
        while self.pending and self.count < _MAX_VALUES:
            identity, obj = self.pending.popleft()
            try:
                self.objects[identity] = self.inspect(obj)
            except Exception:
                self.truncated = True
        if self.pending:
            self.truncated = True
        # Retain numbers only. Do not prolong lifetimes of script variables between pauses.
        trace.previous = self.visible

    def fields(self, pairs):
        result = {}
        for key, value in pairs:
            if type(key) is not str or key.startswith("__") or _exact(type(value), _BLOCKED):
                continue
            if len(result) >= _MAX_FIELDS or self.count >= _MAX_VALUES:
                self.truncated = True
                break
            result[key[:128]] = self.capture(value)
        return result

    def capture(self, value):
        self.count += 1
        cls = type(value)
        name = _name(cls)
        if value is None or _exact(cls, (int, bool, float, complex)):
            if cls is int and value.bit_length() > 1024:
                self.truncated = True
                return name, f"整数（{value.bit_length()} 位二进制）", 0
            return name, str(value), 0
        label = name
        if cls is str:
            label = repr(value[:256])
            if len(value) > 256:
                label += "…"
                self.truncated = True
        key = (id(value), id(cls))
        if key not in self.visible:
            if len(self.visible) >= _MAX_OBJECTS:
                self.truncated = True
                return name, label + " …", 0
            identity = self.trace.previous.get(key)
            if identity is None:
                self.trace.last_id += 1
                identity = self.trace.last_id
            self.visible[key] = identity
            self.pending.append((identity, value))
        return name, label, self.visible[key]

    def inspect(self, value):
        cls = type(value)
        name = _name(cls)
        items, entries, fields = [], [], {}
        budget = min(_MAX_ITEMS, _MAX_VALUES - self.count)
        if cls is str:
            kind = "STRING"
            items = [("str", repr(ch)[1:-1], 0) for ch in value[:budget]]
            self.count += len(items)
        elif _exact(cls, _SEQUENCES):
            kind = "QUEUE" if cls is collections.deque else "ARRAY"
            items = [self.capture(x) for x in itertools.islice(value, budget)]
        elif _exact(cls, _MAPS):
            kind = "MAP"
            limit = min(budget, (_MAX_VALUES - self.count) // 2)
            entries = [(self.capture(k), self.capture(v)) for k, v in itertools.islice(value.items(), limit)]
        elif cls is set or cls is frozenset:
            kind = "SET"
            entries = [(self.capture(x), None) for x in itertools.islice(value, budget)]
        else:
            kind = "OBJECT"
            fields = self.fields(_fields(value))
            if any(key in fields for key in ("val", "value", "data")):
                if "left" in fields and "right" in fields:
                    kind = "TREE_NODE"
                elif "next" in fields:
                    kind = "LIST_NODE"
            return name, kind, len(fields), fields, items, entries
        try:
            total = len(value)
        except OverflowError:
            total = 2147483647
        if total > len(items) + len(entries):
            self.truncated = True
        return name, kind, total, fields, items, entries


class _Trace:
    def __init__(self):
        self.last_id = 0
        self.previous = {}
        # Reserve the original pipes for the debugger. Redirect the actual descriptors,
        # so input(), sys.stdin.buffer and os.read() never consume debugger commands.
        try:
            self.requests = os.fdopen(os.dup(0), "rb")
            self.output = os.fdopen(os.dup(1), "wb")
            for fd, path in enumerate(("studio.in", "studio.out", "studio.err")):
                with open(path, "rb" if fd == 0 else "wb") as stream:
                    os.dup2(stream.fileno(), fd)
        except OSError:
            os._exit(0x0A510124)
        self.receive(None)

    def receive(self, frame):
        request = self.requests.readline().split()
        if not request:
            os._exit(1)
        self.action = request[0]
        self.breaks = set(map(int, request[1:]))
        self.targets = set()
        if self.action in (b"OVER", b"OUT"):
            if self.action == b"OUT":
                frame = frame.f_back
            while frame:
                if frame.f_code.co_filename == "main.py":
                    self.targets.add(id(frame))
                frame = frame.f_back

    def events(self, frame, event, arg):
        if event == "call" and frame.f_code.co_filename != "main.py":
            return None
        if event == "return":
            self.targets.discard(id(frame))
        elif event == "line" and frame.f_lineno > 0:
            if frame.f_lineno in self.breaks:
                self.pause(frame, b"B")
            elif self.action == b"ENTRY":
                self.pause(frame, b"E")
            elif self.action == b"INTO" or id(frame) in self.targets:
                self.pause(frame, b"S")
        return self.events

    def pause(self, frame, event, line=0, exception=""):
        snapshot = _Snapshot(self, frame, line)
        packet = _Packet().write(snapshot)
        self.output.write(event)
        if event == b"X":
            name = exception[:128].encode("utf-8", "replace")
            self.output.write(struct.pack(">i", len(name)) + name)
        self.output.write(struct.pack(">i", len(packet)))
        self.output.write(packet)
        self.output.flush()
        self.receive(frame)
