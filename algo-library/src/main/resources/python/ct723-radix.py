class Solution:  # @4 封装本题解法。
    def expand(self, s: str) -> list[str]:  # @5
        n = len(s)  # @6
        groups = []  # @7
        pos = 0  # @8
        while pos < n:  # @9
            choices = ""  # @10
            if s[pos] == '{':  # @11
                pos += 1  # @12
                while s[pos] != '}':  # @13
                    if s[pos] != ',':  # @14
                        choices += s[pos]  # @15
                    pos += 1  # @17
                letters = list(choices)  # @19
                letters.sort()  # @20
                choices = "".join(letters)  # @21
            else:  # @22
                choices += s[pos]  # @23
            groups.append(choices)  # @25
            pos += 1  # @26
        ans = []  # @28
        count = 1  # @29
        for group in groups:  # @30
            count *= len(group)  # @31
        width = len(groups)  # @33
        for rank in range(0, count):  # @34
            code = rank  # @35
            word = [" "] * width  # @36
            for i in range(width - 1, 0 - 1, -1):  # @37
                group = groups[i]  # @38
                index = code % len(group)  # @39
                word[i] = group[index]  # @40
                code //= len(group)  # @41
            ans.append("".join(word))  # @43
        return ans  # @45
# %%
def solve(data, s):
    text = data.line()
    n = data.range(len(text),1,48)
    count = 1
    i = 0
    while i < n:
        if text[i] == '{':
            i += 1
            seen = set()
            while True:
                data.check(i+1<n and 'a'<=text[i]<='z' and text[i] not in seen,"组内需要不重复的小写字母。")
                seen.add(text[i])
                sep = text[i+1]
                i += 2
                if sep == '}':
                    break
                data.check(sep==',',"需要逗号。")
            count *= len(seen)
            data.range(count,1,96)
        else:
            data.check('a'<=text[i]<='z',"请输入合法分组。")
            i += 1
    return s.expand(text)
