class Solution {
public:
    bool isSubsequence(const string& pattern, const string& text) { // @5
        vector<vector<int>> positions = vector<vector<int>>(); // @6
        for (int code = 0; code < 26; ++code) { // @7
            positions.push_back(vector<int>()); // @8
        }
        for (int i = 0; i < int(text.size()); ++i) { // @10
            int key = static_cast<int>(text[i]) - static_cast<int>('a'); // @11
            positions[key].push_back(i); // @12
        }
        int prev = -1; // @14
        for (char ch : pattern) { // @15
            int key = static_cast<int>(ch) - static_cast<int>('a'); // @16
            int left = 0; // @17
            int right = int(positions[key].size()); // @18
            while (left < right) { // @19
                int mid = (left + right) / 2; // @20
                if (positions[key][mid] <= prev) { // @21
                    left = mid + 1; // @22
                } else { // @23
                    right = mid; // @24
                }
            }
            if (left == int(positions[key].size())) { // @27
                return false; // @28
            }
            prev = positions[key][left]; // @30
        }
        return true; // @32
    }
};
%%
auto pattern = in.line();
auto text = in.line();
in.check(0 <= int(pattern.size()) && int(pattern.size()) <= 48, "pattern 长度应在 0 到 48 之间。"s);
for (char symbol : pattern) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= int(text.size()) && int(text.size()) <= 48, "text 长度应在 0 到 48 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.isSubsequence(pattern, text);
