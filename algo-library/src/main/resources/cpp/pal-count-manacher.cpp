class Solution {
public:
    int countSubstrings(const string& text) { // @5
        string builder = string(); // @6
        builder.push_back('#'); // @7
        for (char ch : text) { // @8
            builder.push_back(ch); // @9
            builder.push_back('#'); // @10
        }
        string padded = builder; // @12
        vector<int> radius = vector<int>(int(padded.size())); // @13
        int center = 0; // @14
        int right = 0; // @15
        int total = 0; // @16
        for (int i = 0; i < int(padded.size()); ++i) { // @17
            if (i < right) { // @18
                int mirror = 2 * center - i; // @19
                radius[i] = std::min(right - i, radius[mirror]); // @20
            }
            int left = i - radius[i] - 1; // @22
            int end = i + radius[i] + 1; // @23
            while (left >= 0 && end < int(padded.size()) && padded[left] == padded[end]) { // @24
                radius[i] += 1; // @25
                left -= 1; // @26
                end += 1; // @27
            }
            if (i + radius[i] > right) { // @29
                center = i; // @30
                right = i + radius[i]; // @31
            }
            total += (radius[i] + 1) / 2; // @33
        }
        return total; // @35
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 48, "text 长度应在 0 到 48 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.countSubstrings(text);
