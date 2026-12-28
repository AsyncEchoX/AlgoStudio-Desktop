"""Wire format consumed by SnapshotPacket.java. Concatenated with each local debugger."""
import struct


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
        return self.data
