class Solution:  # @4 封装解法，每次处理一组独立输入。
    def restore(self, urls: list[str], requests: list[int]) -> list[str]:  # @5
        n = len(urls)  # @6
        table = []  # @7
        codes = [""] * n  # @8
        for i in range(0, n):  # @9
            codes[i] = self.encode(urls[i], table)  # @10
        out = []  # @12
        for i in requests:  # @13
            restored = self.decode(codes[i], table)  # @14
            out.append(restored)  # @15
        return out  # @17
    def encode(self, url: str, table: list[str]) -> str:  # @19
        slot = len(table)  # @20
        table.append(url)  # @21
        prefix = "http:" + "/" + "/t/"  # @22
        return prefix + str(slot)  # @23
    def decode(self, code: str, table: list[str]) -> str:  # @25
        start = code.rfind('/') + 1  # @26
        slot = int(code[start:])  # @27
        return table[slot]  # @28
# %%
def solve(data, s):
    u,r=data.words(),data.ints()
    data.check(len(u) >= 1 and len(u) <= 24 and len(r) <= 32,"网址或请求数量无效。")
    for x in u:data.check(len(x)<=80 and re.fullmatch("https?:[/][/][A-Za-z0-9]+([.-][A-Za-z0-9]+)*(/[A-Za-z0-9_./?=&-]*)?",x),"网址格式无效。")
    for x in r:data.range(x,0,len(u)-1)
    return s.restore(u,r)
