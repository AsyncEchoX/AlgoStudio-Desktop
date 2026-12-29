class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numMatchingSubseq(self, text: str, words: list[str]) -> int:  # @5
        n = len(text)  # @6
        pos = []  # @7
        for i in range(0, 26):  # @8
            pos.append([])  # @9
        for i in range(0, n):  # @11
            pos[ord(text[i])-97].append(i)  # @12
        total = 0  # @14
        for word in words:  # @15
            matched = 0  # @16
            size = len(word)  # @17
            last = -1  # @18
            while matched < size:  # @19
                a = pos[ord(word[matched])-97]  # @20
                left = 0  # @21
                right = len(a)  # @22
                while left < right:  # @23
                    mid = (left + right) // 2  # @24
                    if a[mid] <= last:  # @25
                        left = mid + 1  # @26
                    else:  # @28
                        right = mid  # @29
                if left == len(a):  # @32
                    break  # @33
                last = a[left]  # @35
                matched += 1  # @36
            if matched == size:  # @38
                total += 1  # @39
        return total  # @42
# %%
def solve(data, s):
    t, w = data.line(), data.words()
    data.check(re.fullmatch("[a-z]{1,40}", t) and 1 <= len(w) <= 16, "需要小写串和单词表。")
    for x in w: data.check(re.fullmatch("[a-z]{1,12}", x), "需要小写单词。")
    return s.numMatchingSubseq(t,w)
