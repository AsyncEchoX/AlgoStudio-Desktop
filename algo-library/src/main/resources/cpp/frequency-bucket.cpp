class Solution {
public:
    string frequencySort(const string& text) { // @5
        vector<int> freq = vector<int>(128); // @6
        for (char ch : text) { // @7
            freq[static_cast<int>(ch)] += 1; // @8
        }
        int n = int(text.size()); // @10
        vector<vector<int>> buckets = vector<vector<int>>(); // @11
        for (int i = 0; i < n + 1; ++i) { // @12
            buckets.push_back(vector<int>()); // @13
        }
        for (int code = 0; code < 128; ++code) { // @15
            int count = freq[code]; // @16
            if (count > 0) { // @17
                buckets[count].push_back(code); // @18
            }
        }
        string out = string(); // @21
        for (int count = n; count > 0; --count) { // @22
            for (int code : buckets[count]) { // @23
                out.append(string(count, char(code))); // @24
            }
        }
        return out; // @27
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 60, "text 长度应在 0 到 60 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.frequencySort(text);
