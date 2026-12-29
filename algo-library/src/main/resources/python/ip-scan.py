class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def validIPAddress(self, ip: str) -> str:  # @5
        ipv4 = ip.find('.') >= 0  # @6
        sep = '.' if ipv4 else ':'  # @7
        groups = 0  # @8
        size = 0  # @9
        value = 0  # @10
        for i in range(len(ip) + 1):  # @11
            if i == len(ip) or ip[i] == sep:  # @12
                if size == 0:  # @13
                    return "Neither"  # @14
                groups += 1  # @16
                size = 0  # @17
                value = 0  # @18
            else:  # @19
                ch = ip[i]  # @20
                if ipv4:  # @21
                    if not ('0' <= ch <= '9') or size >= 3 or size > 0 and value == 0:  # @22
                        return "Neither"  # @23
                    value = value * 10 + int(ch)  # @25
                    if value > 255:  # @26
                        return "Neither"  # @27
                else:  # @29
                    if size >= 4 or ch not in "0123456789abcdefABCDEF":  # @30
                        return "Neither"  # @31
                size += 1  # @34
        if ipv4 and groups == 4:  # @37
            return "IPv4"  # @38
        if not ipv4 and groups == 8:  # @40
            return "IPv6"  # @41
        return "Neither"  # @43
# %%
def solve(data, s):
    ip = data.line()
    data.check(0 <= len(ip) and len(ip) <= 64, "ip 长度应在 0 到 64 之间。")
    for symbol in ip:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.validIPAddress(ip)
