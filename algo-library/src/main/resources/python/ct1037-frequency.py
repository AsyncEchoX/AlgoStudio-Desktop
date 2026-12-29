class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findSecretWord(self, words: list[str], limit: int, guess) -> str:  # @5
        n = len(words)  # @6
        live = [0] * (n)  # @7
        for i in range(0, n):  # @8
            live[i] = 1  # @9
        for turn in range(0, limit):  # @11
            freq = [[0] * (26) for _ in range(6)]  # @12
            for j in range(0, n):  # @13
                if live[j] == 1:  # @14
                    for k in range(0, 6):  # @15
                        c = ord(words[j][k]) - 97  # @16
                        freq[k][c] += 1  # @17
            best = -1  # @21
            bound = -1  # @22
            for i in range(0, n):  # @23
                if live[i] == 1:  # @24
                    score = 0  # @25
                    for k in range(0, 6):  # @26
                        c = ord(words[i][k]) - 97  # @27
                        score += freq[k][c]  # @28
                    if score > bound:  # @30
                        best = i  # @31
                        bound = score  # @32
            reply = guess(words[best])  # @36
            if reply == 6:  # @37
                return words[best]  # @38
            for j in range(0, n):  # @40
                if live[j] == 1:  # @41
                    matches = 0  # @42
                    for k in range(0, 6):  # @43
                        if words[best][k] == words[j][k]:  # @44
                            matches += 1  # @45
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
