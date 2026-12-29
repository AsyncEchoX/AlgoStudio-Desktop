class Solution:  # @4 封装本题解法。
    def patternMatching(self, pattern: str, value: str) -> bool:  # @5
        m = len(pattern)  # @6
        n = len(value)  # @7
        count = 0  # @8
        for i in range(0, m):  # @9
            if pattern[i] == 'a':  # @10
                count += 1  # @11
        other = m - count  # @14
        limit = 0 if count == 0 else n // count  # @15
        for x in range(0, limit + 1):  # @16
            left = n - x * count  # @17
            fits = left == 0 if other == 0 else left % other == 0  # @18
            if fits:  # @19
                y = 0 if other == 0 else left // other  # @20
                a = "#"  # @21
                b = "#"  # @22
                pos = 0  # @23
                valid = True  # @24
                for i in range(0, m):  # @25
                    first = pattern[i] == 'a'  # @26
                    width = x if first else y  # @27
                    part = value[pos:pos + width]  # @28
                    if first:  # @29
                        if a == "#":  # @30
                            a = part  # @31
                        valid = a == part  # @33
                    else:  # @34
                        if b == "#":  # @35
                            b = part  # @36
                        valid = b == part  # @38
                    if not valid:  # @40
                        break  # @41
                    pos += width  # @43
                if valid and (count == 0 or other == 0 or a != b):  # @45
                    return True  # @46
        return False  # @50
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),0,16)
    data.check(all(ch in "ab" for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),0,24)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    return s.patternMatching(a, b)
