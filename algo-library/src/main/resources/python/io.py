import re
import sys


class Input:
    def __init__(self, stream):
        self.stream = iter(stream)
        self.started = False

    @staticmethod
    def check(ok, message):
        if not ok:
            raise ValueError(message)

    def line(self):
        raw = next(self.stream, None if self.started else "")
        self.started = True
        self.check(raw is not None, "缺少一行输入，请对照示例分行。")
        text = raw.rstrip("\r\n")
        self.check(len(text) <= 4096, "单行最多 4096 个字符。")
        return "" if text == '""' else text
# @units

    def units(self):
        # 下标和长度按课例约定的 UTF-16 编码单元计算，包括成对的代理项。
        raw = self.line().encode("utf-16-le")
        return "".join(chr(raw[i] | raw[i + 1] << 8) for i in range(0, len(raw), 2))
# @characters

    @staticmethod
    def characters(units):
        raw = units.encode("utf-16-le", errors="surrogatepass")
        return raw.decode("utf-16-le", errors="replace")
# @integer,num,ints,grid,initial,numbers,operations

    def integer(self, token):
        self.check(re.fullmatch(r"[+-]?\d+", token.strip()), "请输入整数。")
        return self.range(int(token), -2**31, 2**31 - 1)
# @integer,num,ints,grid,initial,range,numbers,operations

    def range(self, x, low, high):
        self.check(low <= x <= high, f"数值范围应为 {low} 至 {high}。")
        return x
# @num

    def num(self):
        return self.integer(self.line())
# @ints,grid,words,chars,initial,operations,numbers

    def split(self, text):
        items = re.findall(r"[^ \t,，\[\]]+", text)
        self.check(len(items) <= 128, "每行最多演示 128 项。")
        return items
# @words,chars

    def words(self):
        return self.split(self.line())
# @ints,grid,initial,numbers

    def numbers(self, text):
        return [self.integer(token) for token in self.split(text)]
# @ints

    def ints(self):
        return self.numbers(self.line())
# @grid

    def grid(self):
        text = self.line().strip()
        if text in ("", "[]"):
            return []
        text = re.sub(r"\]\s*[,，]\s*\[", ";", text)
        rows = [self.numbers(row) for row in re.split("[;；]", text)]
        self.check(len(rows) <= 128, "矩阵最多 128 行。")
        self.check(all(row and len(row) == len(rows[0]) for row in rows), "矩阵每行应包含相同数量的整数。")
        return rows
# @chars

    def chars(self):
        rows = [list(row) for row in self.words()]
        self.check(all(len(row) == len(rows[0]) for row in rows), "字符矩阵每行应等长。")
        return rows
# @initial

    def initial(self):
        first = self.line().strip()
        items = [] if first == "-" else self.numbers(first)
        self.check(len(items) <= 64, "初始序列最多 64 项。")
        return items
# @operations

    def operations(self):
        commands = []
        for row in self.stream:
            if row.strip():
                parts = self.split(row.rstrip("\r\n"))
                self.check(parts and len(commands) < 60, "操作不能为空，最多演示 60 条。")
                for value in parts[1:]:
                    self.integer(value)
                commands.append(parts)
        return commands
# @all


def render(value):
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float) and (abs(value) >= 1e7 or 0 < abs(value) < 1e-3):
        # The shared examples use one digit before the decimal point and an uppercase E.
        from decimal import Decimal
        digits, exponent = format(Decimal(str(value)).normalize(), 'E').split('E')
        if '.' not in digits:
            digits += '.0'
        return f"{digits}E{int(exponent)}"
    if isinstance(value, (list, tuple)):
        return "[" + ", ".join(render(x) for x in value) + "]"
    return str(value)


if __name__ == '__main__':
    data = Input(sys.stdin)
    answer = solve(data, Solution())
    data.check(not any(row.strip() for row in data.stream), "输入行数过多。")
    print(render(answer))
