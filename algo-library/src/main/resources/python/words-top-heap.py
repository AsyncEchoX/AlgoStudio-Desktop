class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def topKFrequent(self, words: list[str], k: int) -> list[str]:  # @5
        freq = {}  # @6
        uniqueWords = []  # @7
        for word in words:  # @8
            if word not in freq:  # @9
                uniqueWords.append(word)  # @10
                freq[word] = 0  # @11
            freq[word] += 1  # @13
        heap = []  # @15
        ans = []  # @16
        if k == 0:  # @17
            return ans  # @18
        for word in uniqueWords:  # @20
            if len(heap) < k:  # @21
                heap.append(word)  # @22
                i = len(heap) - 1  # @23
                while i > 0:  # @24
                    parent = (i - 1) // 2  # @25
                    rise = self.worse(heap[i], heap[parent], freq)  # @26
                    if not rise:  # @27
                        break  # @28
                    tmp = heap[i]  # @30
                    heap[i] = heap[parent]  # @31
                    heap[parent] = tmp  # @32
                    i = parent  # @33
            else:  # @35
                replace = self.worse(heap[0], word, freq)  # @36
                if replace:  # @37
                    heap[0] = word  # @38
                    self.sink(heap, freq)  # @39
        while len(heap) > 0:  # @43
            ans.append(heap[0])  # @44
            heap[0] = heap[-1]  # @45
            heap.pop()  # @46
            self.sink(heap, freq)  # @47
        ans.reverse()  # @49
        return ans  # @50

    def worse(self, a: str, b: str, freq: dict[str, int]) -> bool:  # @53
        if freq[a] == freq[b]:  # @54
            return a > b  # @55
        return freq[a] < freq[b]  # @57

    def sink(self, heap: list[str], freq: dict[str, int]) -> None:  # @60
        i = 0  # @61
        while 2 * i + 1 < len(heap):  # @62
            child = 2 * i + 1  # @63
            if child + 1 < len(heap):  # @64
                useRight = self.worse(heap[child + 1], heap[child], freq)  # @65
                if useRight:  # @66
                    child += 1  # @67
            moveUp = self.worse(heap[child], heap[i], freq)  # @70
            if not moveUp:  # @71
                break  # @72
            tmp = heap[i]  # @74
            heap[i] = heap[child]  # @75
            heap[child] = tmp  # @76
            i = child  # @77
        return  # @79
# %%
def solve(data, s):
    words = data.words()
    k = data.num()
    data.check(len(words) <= 45, "最多输入 45 个单词。")
    unique = set()
    for wordIn in words:
        data.check(1 <= len(wordIn) and len(wordIn) <= 16, "单词最长为 16 个字母。")
        for chIn in wordIn:
            data.check('a' <= chIn and chIn <= 'z', "仅输入小写英文字母。")
        unique.add(wordIn)
    data.check(0 <= k and k <= len(unique), "k 应在 0 到不同单词数量之间。")
    return s.topKFrequent(words, k)
