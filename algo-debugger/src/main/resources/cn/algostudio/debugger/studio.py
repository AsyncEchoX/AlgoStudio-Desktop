"""Read-only GDB extension loaded explicitly by AlgoStudio after disabling auto-load.
All values come from DWARF symbols and paused process memory. No inferior calls.
"""
import base64
import collections
import glob
import os
import struct
import sys
import time
import gdb

# Use only the libstdc++ printers shipped with this exact compiler.
_printer_dirs = glob.glob(os.path.join(sys.prefix, "share", "gcc-*", "python"))
if _printer_dirs:
    sys.path.insert(0, _printer_dirs[-1])
    from libstdcxx.v6.printers import register_libstdcxx_printers
    register_libstdcxx_printers(None)

# Stable presentation ids. The address alone is insufficient: the first field can
# have the same address as its enclosing object.
_object_ids = {}
_previous_visible = set()
_MAX_ITEMS = 96
_MAX_OBJECTS = 96
_MAX_FIELDS = 24
_MAX_VALUES = 768
_MAX_STRING = 256
_UNKNOWN_TOTAL = 2147483647
_REFS = {gdb.TYPE_CODE_REF, gdb.TYPE_CODE_RVALUE_REF}
_COMPOSITE = {gdb.TYPE_CODE_STRUCT, gdb.TYPE_CODE_UNION, gdb.TYPE_CODE_ARRAY}
_STL = {
    "vector": "COLLECTION", "array": "COLLECTION", "list": "COLLECTION",
    "forward_list": "COLLECTION", "deque": "QUEUE", "stack": "STACK",
    "queue": "QUEUE", "priority_queue": "HEAP", "map": "MAP",
    "unordered_map": "MAP", "multimap": "MAP", "unordered_multimap": "MAP",
    "set": "SET", "unordered_set": "SET", "multiset": "SET", "unordered_multiset": "SET"
}


def _source(symtab):
    return symtab is not None and symtab.filename.replace("\\", "/").rsplit("/", 1)[-1] == "main.cpp"


def _plain(t):
    return t.strip_typedefs().unqualified()


def _tag(t):
    name = str(t).replace("std::__cxx11::", "std::")
    return name[5:].split("<", 1)[0] if name.startswith("std::") else ""


def _short(t):
    tag = _tag(t)
    if tag == "basic_string":
        return "string"
    if tag in _STL:
        return tag
    return str(t).replace(" [", "[")[:160]


def _escape(text):
    return text.replace("\\", "\\\\").replace("\r", "\\r").replace("\n", "\\n").replace("\t", "\\t").replace("\0", "\\0")


def _scalar(v, t):
    kind = t.code
    if kind == gdb.TYPE_CODE_BOOL:
        return "true" if bool(v) else "false"
    if kind in (gdb.TYPE_CODE_CHAR, gdb.TYPE_CODE_INT):
        number = int(v)
        if str(t) == "char":
            return "'" + _escape(chr(number & 255)) + "'"
        return str(number)
    if kind == gdb.TYPE_CODE_FLT:
        return str(float(v))
    return str(v)[:128]


class _Snapshot:
    def __init__(self):
        self.frames = []
        self.visible = set()
        self.objects = {}
        self.queued = set()
        self.todo = collections.deque()
        self.count = 0
        self.truncated = False
        self.deadline = time.monotonic() + 3.0
        self.depth = 0
        self.thread = str(gdb.selected_thread().num)

    def full(self):
        if self.count >= _MAX_VALUES or time.monotonic() > self.deadline:
            self.truncated = True
            return True
        return False

    def capture(self, value):
        if self.full():
            return ("", "…", 0)
        self.count += 1
        if not isinstance(value, gdb.Value):
            return (type(value).__name__, str(value)[:128], 0)
        typename = _short(value.type)
        try:
            if value.is_optimized_out:
                return (typename, "不可见", 0)
            t = _plain(value.type)
            if t.code in _REFS:
                value = value.referenced_value()
                t = _plain(value.type)
            pointer = t.code == gdb.TYPE_CODE_PTR
            if pointer:
                address = int(value)
                if not address:
                    return (typename, "nullptr", 0)
                t = _plain(t.target())
                if t.code in (gdb.TYPE_CODE_VOID, gdb.TYPE_CODE_FUNC):
                    return (typename, hex(address), 0)
                value = value.dereference()
            elif t.code not in _COMPOSITE:
                return (_short(t), _scalar(value, t), 0)
            else:
                address = int(value.address) if value.address is not None else None

            if address is None:
                key = ("temp", self.count, str(t))
            else:
                key = (address, str(t))
            identity = _object_ids.setdefault(key, len(_object_ids) + 1)
            tag = _tag(t)
            label = _short(t)
            if tag == "basic_string":
                if identity not in self.objects:
                    txt, size = self.string(value)
                    if len(self.queued) + len(self.objects) < _MAX_OBJECTS:
                        chars = [("char", _escape(c), 0) for c in txt[:_MAX_ITEMS]]
                        self.objects[identity] = (label, "STRING", size, {}, chars, [])
                    else:
                        self.truncated = True
                    if len(txt) > _MAX_ITEMS:
                        self.truncated = True
                else:
                    txt, size = self.string(value)
                label = '"' + _escape(txt) + '"'
            elif identity not in self.queued and identity not in self.objects:
                if len(self.queued) + len(self.objects) < _MAX_OBJECTS:
                    self.todo.append((identity, value, t))
                    self.queued.add(identity)
                else:
                    self.truncated = True
            return (typename if pointer else _short(t), label, identity)
        except Exception:
            return (typename, "暂不可读", 0)

    def string(self, value):
        # Read the exact number of bytes, preserving embedded NULs and UTF-8.
        size = int(value["_M_string_length"])
        if size < 0 or size > 256 * 1024 * 1024:
            raise ValueError("invalid string length")
        data = b""
        if size:
            data = bytes(gdb.selected_inferior().read_memory(int(value["_M_dataplus"]["_M_p"]), min(size, _MAX_STRING * 4)))
        text = data.decode("utf-8", "replace")
        if len(text) > _MAX_STRING or len(data) < size:
            self.truncated = True
            return text[:_MAX_STRING] + "…", _UNKNOWN_TOTAL if len(data) < size else len(text)
        return text, len(text)

    def read_array(self, value):
        low, high = _plain(value.type).range()
        size = max(0, int(high) - int(low) + 1)
        items = []
        for i in range(min(size, _MAX_ITEMS)):
            if self.full():
                break
            items.append(self.capture(value[int(low) + i]))
        if size > len(items):
            self.truncated = True
        return size, items

    def container(self, value, tag):
        kind = _STL[tag]
        if tag in ("queue", "stack", "priority_queue"):
            value = value["c"]
            tag = _tag(_plain(value.type))
        if tag == "array":
            size, items = self.read_array(value["_M_elems"])
            return (kind, size, {}, items, [])
        printer = gdb.default_visualizer(value)
        if not printer or not hasattr(printer, "children"):
            return None
        elements = iter(printer.children())
        items, entries = [], []
        size = None
        try:
            if tag in ("map", "multimap", "set", "multiset"):
                size = int(value["_M_t"]["_M_impl"]["_M_node_count"])
            elif tag.startswith("unordered_"):
                size = int(value["_M_h"]["_M_element_count"])
            elif tag == "vector":
                impl = value["_M_impl"]
                size = int(impl["_M_finish"] - impl["_M_start"])
            elif hasattr(printer, "num_children"):
                size = int(printer.num_children())
        except Exception:
            size = None
        for _ in range(_MAX_ITEMS):
            if self.full():
                break
            try:
                first = self.capture(next(elements)[1])
                if kind == "MAP":
                    entries.append((first, self.capture(next(elements)[1])))
                elif kind == "SET":
                    entries.append((first, None))
                else:
                    items.append(first)
            except StopIteration:
                break
        shown = len(items) + len(entries)
        if size is None or size < shown:
            size = shown
            if self.full():
                size = _UNKNOWN_TOTAL
            elif shown == _MAX_ITEMS:
                try:
                    next(elements)
                    # forward_list and some custom printers have no constant-time
                    # length. One extra element proves truncation, not an exact size.
                    size = _UNKNOWN_TOTAL
                except StopIteration:
                    pass
        if size > shown:
            self.truncated = True
        return (kind, size, {}, items, entries)

    def inspect(self, value, t):
        name = _short(t)
        if t.code == gdb.TYPE_CODE_ARRAY:
            size, items = self.read_array(value)
            return name, "ARRAY", size, {}, items, []
        if t.code not in _COMPOSITE:
            return name, "OBJECT", 1, {"*": self.capture(value)}, [], []
        tag = _tag(t)
        if tag in _STL:
            decoded = self.container(value, tag)
            if decoded:
                return (name,) + decoded
        members = {}
        for f in t.fields():
            if not f.name or f.artificial:
                continue
            if len(members) >= _MAX_FIELDS or self.full():
                self.truncated = True
                break
            try:
                members[f.name] = self.capture(value.cast(f.type) if f.is_base_class else value[f])
            except Exception:
                members[f.name] = (_short(f.type), "暂不可读", 0)
        kind = "OBJECT"
        if any(label in members for label in ("val", "value", "data")):
            if "left" in members and "right" in members:
                kind = "TREE_NODE"
            elif "next" in members:
                kind = "LIST_NODE"
        return name, kind, len(members), members, [], []

    def locals(self, frame, line):
        block = frame.block()
        result = {}
        try:
            stack = int(frame.read_register("sp"))
        except Exception:
            stack = self.depth
        while block is not None and not block.is_static and not block.is_global:
            for symbol in block:
                if not (symbol.is_argument or symbol.is_variable):
                    continue
                if symbol.name in result or symbol.name.startswith("__") or symbol.name.startswith("D."):
                    continue
                # DWARF enumerates an entire block even when the program is paused
                # BEFORE a constructor/declaration. Do not dereference its stack slot.
                # Loop counters can revisit their declaration line after initialization.
                if _source(symbol.symtab) and symbol.line and not symbol.is_argument:
                    key = (self.thread, stack, block.start, symbol.line, symbol.name)
                    if symbol.line > line or (symbol.line == line and key not in _previous_visible):
                        continue
                    self.visible.add(key)
                if len(result) >= _MAX_FIELDS or self.full():
                    self.truncated = True
                    return result
                try:
                    result[symbol.name] = self.capture(symbol.value(frame))
                except Exception:
                    result[symbol.name] = ("", "暂不可读", 0)
            block = block.superblock
        return result

    def globals(self, frame):
        result = {}
        block = frame.block()
        for level in (block.static_block, block.global_block):
            if level is None:
                continue
            for symbol in level:
                if not symbol.is_variable or not _source(symbol.symtab) or symbol.name.startswith("__"):
                    continue
                if len(result) >= _MAX_FIELDS or self.full():
                    self.truncated = True
                    return result
                try:
                    result["::" + symbol.name] = self.capture(symbol.value(frame))
                except Exception:
                    pass
        return result

    def read(self):
        frame = gdb.newest_frame()
        shared = None
        while frame and self.depth < 32:
            self.depth += 1
            line = frame.find_sal()
            if line.line > 0 and _source(line.symtab):
                method = (frame.name() or "?")[:160]
                if "(" not in method:
                    method += "()"
                try:
                    local = self.locals(frame, line.line)
                    if shared is None:
                        shared = self.globals(frame)
                    local.update(shared)
                except Exception:
                    local = {"调试信息": ("", "本帧无可见变量表", 0)}
                self.frames.append((method, line.line, local))
            frame = frame.older()
        if frame:
            self.truncated = True
        while self.todo and not self.full() and len(self.objects) < _MAX_OBJECTS:
            identity, value, t = self.todo.popleft()
            try:
                self.objects[identity] = self.inspect(value, t)
            except Exception:
                self.truncated = True
            finally:
                self.queued.remove(identity)
        if self.todo:
            self.truncated = True


class _Packet:
    def __init__(self):
        self.data = bytearray()

    def number(self, v):
        self.data.extend(struct.pack(">i", min(2147483647, max(0, int(v)))))

    def identity(self, v):
        self.data.extend(struct.pack(">q", v))

    def string(self, value):
        data = str(value)[:1024].encode("utf-8", "replace")
        self.number(len(data))
        self.data.extend(data)

    def variable(self, value):
        self.string(value[0])
        self.string(value[1])
        self.identity(value[2])

    def fields(self, values):
        self.number(len(values))
        for name, value in values.items():
            self.string(name)
            self.variable(value)

    def write(self, snapshot):
        self.number(1)
        self.number(snapshot.depth)
        self.data.append(int(snapshot.truncated))
        self.string(snapshot.thread)
        self.number(len(snapshot.frames))
        for method, line, values in snapshot.frames:
            self.string(method)
            self.number(line)
            self.fields(values)
        self.number(len(snapshot.objects))
        for identity, obj in snapshot.objects.items():
            name, kind, size, fields, items, entries = obj
            self.identity(identity)
            self.string(name)
            self.string(kind)
            self.number(size)
            self.fields(fields)
            self.number(len(items))
            for value in items:
                self.variable(value)
            self.number(len(entries))
            for key, value in entries:
                self.variable(key)
                self.data.append(int(value is not None))
                if value is not None:
                    self.variable(value)
        return base64.b64encode(self.data).decode("ascii")


def algostudio_snapshot():
    global _previous_visible
    snapshot = _Snapshot()
    snapshot.read()
    _previous_visible = snapshot.visible
    gdb.write("ASFRAME:" + _Packet().write(snapshot) + "\n")
