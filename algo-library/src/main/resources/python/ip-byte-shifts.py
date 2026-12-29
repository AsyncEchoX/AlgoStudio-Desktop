class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def convertIP(self, address: str, number: int) -> list[str]:  # @5
        parts = address.split(".")  # @6
        value = 0  # @7
        for part in parts:  # @8
            value = (value << 8) | int(part)  # @9
        octets = []  # @11
        for i in range(4):  # @12
            shift = (3 - i) * 8  # @13
            octet = (number >> shift) & 255  # @14
            octets.append(str(octet))  # @15
        ans = []  # @17
        ans.append(str(value))  # @18
        ans.append(".".join(octets))  # @19
        return ans  # @20
# %%
def solve(data, s):
    address = data.line()
    token = data.line().strip()
    data.check(re.fullmatch(r"[+-]?\d+", token), "请填写十进制整数。")
    number = int(token)
    data.check(7 <= len(address) and len(address) <= 15, "address 长度应在 7 到 15 之间。")
    for symbol in address:
        data.check(symbol in "0123456789.", "请对照题目限定的字符范围输入。")
    data.check(0 <= number and number <= 4294967295, "number 取值为 0 至 4294967295。")
    piecesIn = address.split(".")
    data.check(len(piecesIn) == 4, "IPv4 应当有四段。")
    for partIn in piecesIn:
        data.check((1 <= len(partIn) and len(partIn) <= 3) and (len(partIn) == 1 or partIn[0] != '0') and int(partIn) <= 255, "每段应在 0 到 255 之间，不允许前导零。")
    return s.convertIP(address, number)
