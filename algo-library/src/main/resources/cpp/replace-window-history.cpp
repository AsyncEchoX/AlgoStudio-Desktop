class Solution {
public:
    int characterReplacement(const string& text, int k) { // @5
        vector<int> counts = vector<int>(26); // @6
        int left = 0; // @7
        int most = 0; // @8
        for (int right = 0; right < int(text.size()); ++right) { // @9
            int code = static_cast<int>(text[right]) - static_cast<int>('A'); // @10
            counts[code] += 1; // @11
            most = std::max(most, counts[code]); // @12
            if (right - left + 1 > most + k) { // @13
                int drop = static_cast<int>(text[left]) - static_cast<int>('A'); // @14
                counts[drop] -= 1; // @15
                left += 1; // @16
            }
        }
        return int(text.size()) - left; // @19
    }
};
%%
auto text = in.line();
auto k = in.num();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("ABCDEFGHIJKLMNOPQRSTUVWXYZ"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= k && k <= int(text.size()), "替换次数为零至原串长度。"s);
return s.characterReplacement(text, k);
