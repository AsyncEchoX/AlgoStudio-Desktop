class Solution:  # @4 封装解法，每次处理一组独立输入。
    def snakeGame(self, w: int, h: int, food: list[list[int]], s: str) -> list[int]:  # @5
        n = len(s)  # @6
        out = [0] * (n)  # @7
        score = 0  # @8
        alive = True  # @9
        count = len(food)  # @10
        if count > 0 and food[0][0] == 0 and food[0][1] == 0:  # @11
            raise ValueError("食物不能与蛇身重合。")  # @12
        history = [0] * (n + 1)  # @14
        tail = 0  # @15
        head = 0  # @16
        for i in range(0, n):  # @17
            out[i] = -1  # @18
            if alive:  # @19
                pos = history[head]  # @20
                d = s[i]  # @21
                r = pos // w  # @22
                c = pos % w  # @23
                if d == 'U':  # @24
                    r -= 1  # @25
                if d == 'D':  # @27
                    r += 1  # @28
                if d == 'L':  # @30
                    c -= 1  # @31
                if d == 'R':  # @33
                    c += 1  # @34
                eat = score < count and r == food[score][0] and c == food[score][1]  # @36
                if eat == False:  # @37
                    tail += 1  # @38
                next = r * w + c  # @40
                alive = r >= 0 and r < h and c >= 0 and c < w  # @41
                for j in range(tail, head + 1):  # @42
                    if history[j] == next:  # @43
                        alive = False  # @44
                if alive:  # @47
                    head += 1  # @48
                    history[head] = next  # @49
                    if eat:  # @50
                        score += 1  # @51
                        if score < count:  # @52
                            fresh = food[score][0] * w + food[score][1]  # @53
                            for j in range(tail, head + 1):  # @54
                                if history[j] == fresh:  # @55
                                    raise ValueError("食物不能与蛇身重合。")  # @56
                    out[i] = score  # @61
        return out  # @65
# %%
def solve(data, s):
    w,h,f,d=data.range(data.num(),1,8),data.range(data.num(),1,8),data.grid(),data.line()
    data.check(len(f)<=12 and re.fullmatch("[UDLR]{1,24}",d),"操作无效。")
    for p in f: data.check(len(p)==2 and 0<=p[0]<h and 0<=p[1]<w,"食物位置无效。")
    return s.snakeGame(w,h,f,d)
