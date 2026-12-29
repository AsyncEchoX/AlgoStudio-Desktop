class Solution {
public:
    int minCut(const string& text) { // @5
        int n = int(text.size()); // @6
        if (n == 0) { // @7
            return 0; // @8
        }
        vector<vector<bool>> pal = vector<vector<bool>>(n, vector<bool>(n)); // @10
        vector<int> parts = vector<int>(n + 1); // @11
        for (int right = 0; right < n; ++right) { // @12
            parts[right + 1] = right + 1; // @13
            for (int left = 0; left < right + 1; ++left) { // @14
                pal[left][right] = text[left] == text[right] && (right - left < 2 || bool(pal[left + 1][right - 1])); // @15
                if (bool(pal[left][right])) { // @16
                    parts[right + 1] = std::min(parts[right + 1], parts[left] + 1); // @17
                }
            }
        }
        return parts[n] - 1; // @21
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 32, "text 长度应在 0 到 32 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.minCut(text);
