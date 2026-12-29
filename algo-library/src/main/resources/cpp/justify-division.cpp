class Solution {
public:
    vector<string> fullJustify(vector<string>& words, int width) { // @5
        vector<string> answer = vector<string>(); // @6
        int left = 0; // @7
        while (left < int(words.size())) { // @8
            int right = left; // @9
            int letters = 0; // @10
            while (right < int(words.size()) && letters + int(words[right].size()) + right - left <= width) { // @11
                letters += int(words[right].size()); // @12
                right += 1; // @13
            }
            int gaps = right - left - 1; // @15
            int spaces = width - letters; // @16
            string line = string(); // @17
            for (int i = left; i < right; ++i) { // @18
                if (i > left) { // @19
                    int count = 1; // @20
                    if (right < int(words.size())) { // @21
                        count = spaces / gaps; // @22
                        if (i - left <= spaces % gaps) { // @23
                            count += 1; // @24
                        }
                    }
                    line.append(string(count, ' ')); // @27
                }
                line.append(words[i]); // @29
            }
            line.append(string(width - int(line.size()), ' ')); // @31
            answer.push_back(line); // @32
            left = right; // @33
        }
        return answer; // @35
    }
};
%%
auto words = in.words();
auto width = in.num();
in.check(1 <= int(words.size()) && int(words.size()) <= 20, "输入 1 至 20 个单词。"s);
in.check(1 <= width && width <= 36, "width 取值为 1 至 36。"s);
for (const auto& token : words) {
    in.check(1 <= int(token.size()) && int(token.size()) <= width, "每个单词长度应在 1 至行宽之间。"s);
    for (char cIn : token) {
        in.check(33 <= static_cast<int>(cIn) && static_cast<int>(cIn) <= 126, "请使用可打印的非空白英文字符。"s);
    }
}
return s.fullJustify(words, width);
