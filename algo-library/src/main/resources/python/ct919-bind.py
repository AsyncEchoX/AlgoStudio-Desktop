class Solution:  # @4 封装本题解法。
    def patternMatching(self, pattern: str, value: str) -> bool:  # @5
        m = len(pattern)  # @6
        n = len(value)  # @7
        stack = []  # @8
        stack.append([0, 0, 0, -1, 0, -1])  # @9
        while stack:  # @10
            state = stack.pop()  # @11
            i = state[0]  # @12
            pos = state[1]  # @13
            if i == m:  # @14
                if pos == n:  # @15
                    return True  # @16
            else:  # @18
                slot = 2 if pattern[i] == 'a' else 4  # @19
                other = 6 - slot  # @20
                width = state[slot + 1]  # @21
                if width < 0:  # @22
                    for k in range(n - pos, 0 - 1, -1):  # @23
                        equal = state[other + 1] == k and value[pos:pos+k] == value[state[other]:state[other]+k]  # @24
                        if not equal:  # @25
                            next = state.copy()  # @26
                            next[slot] = pos  # @27
                            next[slot + 1] = k  # @28
                            next[0] = i + 1  # @29
                            next[1] = pos + k  # @30
                            stack.append(next)  # @31
                else:  # @34
                    start = state[slot]  # @35
                    if pos + width <= n and value[pos:pos+width] == value[start:start+width]:  # @36
                        state[0] = i + 1  # @37
                        state[1] = pos + width  # @38
                        stack.append(state)  # @39
        return False  # @44
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),0,16)
    data.check(all(ch in "ab" for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),0,24)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    return s.patternMatching(a, b)
