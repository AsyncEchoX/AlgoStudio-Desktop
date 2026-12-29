class Solution {
public:
    string validIPAddress(const string& ip) { // @5
        if (ip.find('.') != string::npos) { // @6
            vector<string> parts = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= ip.size(); ++end) if (end == ip.size() || ip[end] == "."s[0]) { parts.push_back(ip.substr(start, end - start)); start = end + 1; } return parts; }(); // @7
            if (int(parts.size()) != 4) { // @8
                return "Neither"s; // @9
            }
            for (const auto& part : parts) { // @11
                if (int(part.size()) < 1 || int(part.size()) > 3 || int(part.size()) > 1 && part[0] == '0') { // @12
                    return "Neither"s; // @13
                }
                for (char ch : part) { // @15
                    if (!(ch >= '0' && ch <= '9')) { // @16
                        return "Neither"s; // @17
                    }
                }
                if (stoi(part) > 255) { // @20
                    return "Neither"s; // @21
                }
            }
            return "IPv4"s; // @24
        }
        vector<string> parts = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= ip.size(); ++end) if (end == ip.size() || ip[end] == ":"s[0]) { parts.push_back(ip.substr(start, end - start)); start = end + 1; } return parts; }(); // @26
        if (int(parts.size()) != 8) { // @27
            return "Neither"s; // @28
        }
        for (const auto& part : parts) { // @30
            if (int(part.size()) < 1 || int(part.size()) > 4) { // @31
                return "Neither"s; // @32
            }
            for (char ch : part) { // @34
                if ("0123456789abcdefABCDEF"s.find(ch) == string::npos) { // @35
                    return "Neither"s; // @36
                }
            }
        }
        return "IPv6"s; // @40
    }
};
%%
auto ip = in.line();
in.check(0 <= int(ip.size()) && int(ip.size()) <= 64, "ip 长度应在 0 到 64 之间。"s);
for (char symbol : ip) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
return s.validIPAddress(ip);
