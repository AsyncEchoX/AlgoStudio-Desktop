class Solution {
public:
    string validIPAddress(const string& ip) { // @5
        bool ipv4 = int(ip.find('.')) >= 0; // @6
        char sep = ipv4 ? '.' : ':'; // @7
        int groups = 0; // @8
        int size = 0; // @9
        int value = 0; // @10
        for (int i = 0; i < int(ip.size()) + 1; ++i) { // @11
            if (i == int(ip.size()) || ip[i] == sep) { // @12
                if (size == 0) { // @13
                    return "Neither"s; // @14
                }
                groups += 1; // @16
                size = 0; // @17
                value = 0; // @18
            } else { // @19
                char ch = ip[i]; // @20
                if (ipv4) { // @21
                    if (!(ch >= '0' && ch <= '9') || size >= 3 || size > 0 && value == 0) { // @22
                        return "Neither"s; // @23
                    }
                    value = value * 10 + (ch - '0'); // @25
                    if (value > 255) { // @26
                        return "Neither"s; // @27
                    }
                } else { // @29
                    if (size >= 4 || "0123456789abcdefABCDEF"s.find(ch) == string::npos) { // @30
                        return "Neither"s; // @31
                    }
                }
                size += 1; // @34
            }
        }
        if (ipv4 && groups == 4) { // @37
            return "IPv4"s; // @38
        }
        if (!ipv4 && groups == 8) { // @40
            return "IPv6"s; // @41
        }
        return "Neither"s; // @43
    }
};
%%
auto ip = in.line();
in.check(0 <= int(ip.size()) && int(ip.size()) <= 64, "ip 长度应在 0 到 64 之间。"s);
for (char symbol : ip) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
return s.validIPAddress(ip);
