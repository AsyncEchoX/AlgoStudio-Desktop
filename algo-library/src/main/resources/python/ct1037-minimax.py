class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findSecretWord(self, words: list[str], limit: int, guess) -> str:  # @5
        n = len(words)  # @6
        live = [0] * (n)  # @7
        for i in range(0, n):  # @8
            live[i] = 1  # @9
        same = [[0] * (n) for _ in range(n)]  # @11
        for i in range(0, n):  # @12
            for j in range(0, n):  # @13
                for k in range(0, 6):  # @14
                    if words[i][k] == words[j][k]:  # @15
                        same[i][j] += 1  # @16
        for turn in range(0, limit):  # @21
            best = -1  # @22
            bound = n + 1  # @23
            for i in range(0, n):  # @24
                if live[i] == 1:  # @25
                    score = 0  # @26
                    bucket = [0] * (7)  # @27
                    for j in range(0, n):  # @28
                        if live[j] == 1:  # @29
                            hits = same[i][j]  # @30
                            bucket[hits] += 1  # @31
                            score = max(score, bucket[hits])  # @32
                    if score < bound:  # @35
                        best = i  # @36
                        bound = score  # @37
            reply = guess(words[best])  # @41
            if reply == 6:  # @42
                return words[best]  # @43
            for j in range(0, n):  # @45
                if live[j] == 1:  # @46
                    matches = same[best][j]  # @47
                    if matches != reply:  # @48
                        live[j] = 0  # @49
        return ""  # @54
# %%
def solve(data, s):
    words,secret,limit=data.words(),data.line(),data.range(data.num(),10,30)
    valid=set(words)
    data.check(len(words)<=10 and len(valid)==len(words) and secret in valid,"词表或秘密词无效。")
    for w in words:data.check(re.fullmatch("[a-z]{6}",w),"需要六位小写单词。")
    calls=0
    def guess(w):
        nonlocal calls
        calls+=1
        data.check(w in valid and calls<=limit,"猜测无效或超限。")
        return sum(c==d for c,d in zip(w,secret))
    return s.findSecretWord(words,limit,guess)
