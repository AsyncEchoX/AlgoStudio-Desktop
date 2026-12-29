class Solution:  # @4 封装解法，每次处理一组独立输入。
    def restore(self, urls: list[str], requests: list[int]) -> list[str]:  # @5
        n = len(urls)  # @6
        table = [""] * 53  # @7
        codes = [""] * n  # @8
        for i in range(0, n):  # @9
            codes[i] = self.encode(urls[i], table)  # @10
        out = []  # @12
        for i in requests:  # @13
            restored = self.decode(codes[i], table)  # @14
            out.append(restored)  # @15
        return out  # @17
    def encode(self, url: str, table: list[str]) -> str:  # @19
        slot = 0  # @20
        width = len(url)  # @21
        for j in range(0, width):  # @22
            slot = (slot * 31 + ord(url[j])) % 53  # @23
        while table[slot] and table[slot] != url:  # @25
            slot = (slot + 1) % 53  # @26
        table[slot] = url  # @28
        prefix = "http:" + "/" + "/t/"  # @29
        return prefix + str(slot)  # @30
    def decode(self, code: str, table: list[str]) -> str:  # @32
        start = code.rfind('/') + 1  # @33
        slot = int(code[start:])  # @34
        return table[slot]  # @35
# %%
def solve(data, s):
    u,r=data.words(),data.ints()
    data.check(len(u) >= 1 and len(u) <= 24 and len(r) <= 32,"网址或请求数量无效。")
    for x in u:data.check(len(x)<=80 and re.fullmatch("https?:[/][/][A-Za-z0-9]+([.-][A-Za-z0-9]+)*(/[A-Za-z0-9_./?=&-]*)?",x),"网址格式无效。")
    for x in r:data.range(x,0,len(u)-1)
    return s.restore(u,r)
