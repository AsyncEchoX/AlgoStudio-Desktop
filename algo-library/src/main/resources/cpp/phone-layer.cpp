class Solution {
public:
    vector<string> letterCombinations(const string& digits) { // @5
        vector<string> ans = vector<string>(); // @6
        if (int(digits.size()) == 0) { // @7
            return ans; // @8
        }
        vector<string> keys = vector<string>{""s, ""s, "abc"s, "def"s, "ghi"s, "jkl"s, "mno"s, "pqrs"s, "tuv"s, "wxyz"s}; // @10
        ans.push_back(""s); // @11
        for (char button : digits) { // @12
            string letters = keys[(button - '0')]; // @13
            vector<string> layer = vector<string>(); // @14
            for (const auto& prefix : ans) { // @15
                for (char ch : letters) { // @16
                    layer.push_back(prefix + ch); // @17
                }
            }
            ans = layer; // @20
        }
        return ans; // @22
    }
};
%%
auto digits = in.line();
in.check(0 <= int(digits.size()) && int(digits.size()) <= 3, "digits 长度应在 0 到 3 之间。"s);
for (char symbol : digits) {
    in.check("23456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.letterCombinations(digits);
