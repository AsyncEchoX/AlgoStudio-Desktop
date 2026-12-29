class Solution {
public:
    string removeKdigits(const string& num, int k) { // @5
        int start = 0; // @6
        string out = string(); // @7
        for (int i = 0; i < int(num.size()) - k; ++i) { // @8
            int best = start; // @9
            for (int j = start + 1; j < k + i + 1; ++j) { // @10
                if (num[j] < num[best]) { // @11
                    best = j; // @12
                }
            }
            if (int(out.size()) > 0 || num[best] != '0') { // @15
                out.push_back(num[best]); // @16
            }
            start = best + 1; // @18
        }
        return int(out.size()) == 0 ? "0"s : out; // @20
    }
};
%%
auto num = in.line();
auto k = in.num();
in.check(1 <= int(num.size()) && int(num.size()) <= 64, "num 长度应在 1 到 64 之间。"s);
for (char symbol : num) {
    in.check("0123456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= k && k <= int(num.size()), "删除数不能超过数字串长度。"s);
return s.removeKdigits(num, k);
