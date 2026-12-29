class Solution {
public:
    vector<string> convertIP(const string& address, long long number) { // @5
        vector<string> parts = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= address.size(); ++end) if (end == address.size() || address[end] == "."s[0]) { parts.push_back(address.substr(start, end - start)); start = end + 1; } return parts; }(); // @6
        long long value = 0LL; // @7
        for (const auto& part : parts) { // @8
            value = value << 8 | stoi(part); // @9
        }
        vector<string> octets = vector<string>(); // @11
        for (int i = 0; i < 4; ++i) { // @12
            int shift = (3 - i) * 8; // @13
            long long octet = number >> shift & 255; // @14
            octets.push_back(to_string(octet)); // @15
        }
        vector<string> ans = vector<string>(); // @17
        ans.push_back(to_string(value)); // @18
        ans.push_back([&] { string text; for (int k = 0; k < int(octets.size()); ++k) { if (k) text += "."s; text += octets[k]; } return text; }()); // @19
        return ans; // @20
    }
};
%%
auto address = in.line();
istringstream numberInput(in.line());
long long number;
in.check(bool(numberInput >> number) && (numberInput >> ws).eof(), "需要 64 位整数");
in.check(7 <= int(address.size()) && int(address.size()) <= 15, "address 长度应在 7 到 15 之间。"s);
for (char symbol : address) {
    in.check("0123456789."s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= number && number <= 4294967295LL, "number 取值为 0 至 4294967295。"s);
vector<string> piecesIn = [&] { vector<string> parts; size_t start = 0; for (size_t end = 0; end <= address.size(); ++end) if (end == address.size() || address[end] == "."s[0]) { parts.push_back(address.substr(start, end - start)); start = end + 1; } return parts; }();
in.check(int(piecesIn.size()) == 4, "IPv4 应当有四段。"s);
for (const auto& partIn : piecesIn) {
    in.check((1 <= int(partIn.size()) && int(partIn.size()) <= 3) && (int(partIn.size()) == 1 || partIn[0] != '0') && stoi(partIn) <= 255, "每段应在 0 到 255 之间，不允许前导零。"s);
}
return s.convertIP(address, number);
