class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def validIPAddress(self, ip: str) -> str:  # @5
        if '.' in ip:  # @6
            parts = ip.split(".")  # @7
            if len(parts) != 4:  # @8
                return "Neither"  # @9
            for part in parts:  # @11
                if len(part) < 1 or len(part) > 3 or len(part) > 1 and part[0] == '0':  # @12
                    return "Neither"  # @13
                for ch in part:  # @15
                    if not ('0' <= ch <= '9'):  # @16
                        return "Neither"  # @17
                if int(part) > 255:  # @20
                    return "Neither"  # @21
            return "IPv4"  # @24
        parts = ip.split(":")  # @26
        if len(parts) != 8:  # @27
            return "Neither"  # @28
        for part in parts:  # @30
            if len(part) < 1 or len(part) > 4:  # @31
                return "Neither"  # @32
            for ch in part:  # @34
                if ch not in "0123456789abcdefABCDEF":  # @35
                    return "Neither"  # @36
        return "IPv6"  # @40
# %%
def solve(data, s):
    ip = data.line()
    data.check(0 <= len(ip) and len(ip) <= 64, "ip 长度应在 0 到 64 之间。")
    for symbol in ip:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.validIPAddress(ip)
