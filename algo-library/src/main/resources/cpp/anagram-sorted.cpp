class Solution {
public:
    bool isAnagram(const string& a, const string& b) { // @5
        if (int(a.size()) != int(b.size())) { // @6
            return false; // @7
        }
        vector<char> first = vector<char>(a.begin(), a.end()); // @9
        vector<char> second = vector<char>(b.begin(), b.end()); // @10
        sort(first.begin(), first.end()); // @11
        sort(second.begin(), second.end()); // @12
        for (int i = 0; i < int(first.size()); ++i) { // @13
            if (first[i] != second[i]) { // @14
                return false; // @15
            }
        }
        return true; // @18
    }
};
%%
auto a = in.line();
auto b = in.line();
in.check(0 <= int(a.size()) && int(a.size()) <= 64, "a 长度应在 0 到 64 之间。"s);
for (char symbol : a) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= int(b.size()) && int(b.size()) <= 64, "b 长度应在 0 到 64 之间。"s);
for (char symbol : b) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.isAnagram(a, b);
