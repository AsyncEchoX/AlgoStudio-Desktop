class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def compress(self, letters: list[str]) -> int:  # @5
        read = 0  # @6
        write = 0  # @7
        while read < len(letters):  # @8
            start = read  # @9
            ch = letters[read]  # @10
            while read < len(letters) and letters[read] == ch:  # @11
                read += 1  # @12
            letters[write] = ch  # @14
            write += 1  # @15
            count = read - start  # @16
            if count > 1:  # @17
                power = 1  # @18
                while power <= count // 10:  # @19
                    power *= 10  # @20
                while power > 0:  # @22
                    letters[write] = chr(ord('0') + count // power % 10)  # @23
                    write += 1  # @24
                    power //= 10  # @25
        return write  # @29
# %%
def solve(data, s):
    letters = list(data.line())
    data.check(1 <= len(letters) and len(letters) <= 100, "letters 长度应在 1 到 100 之间。")
    for symbol in letters:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    size = s.compress(letters)
    return [size, ''.join(letters[:size])]
