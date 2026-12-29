class Solution {
public:
    bool isAnagram(const string& a, const string& b) { // @5
        if (int(a.size()) != int(b.size())) { // @6
            return false; // @7
        }
        vector<int> counts = vector<int>(26); // @9
        for (char ch : a) { // @10
            counts[ch - 'a'] += 1; // @11
        }
        for (char ch : b) { // @13
            int pos = ch - 'a'; // @14
            if (counts[pos] == 0) { // @15
                return false; // @16
            }
            counts[pos] -= 1; // @18
        }
        return true; // @20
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
