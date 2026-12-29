class Solution {
public:
    vector<string> fullJustify(vector<string>& words, int width) { // @5
        vector<string> result = vector<string>(); // @6
        int start = 0; // @7
        while (start < int(words.size())) { // @8
            int end = start + 1; // @9
            int left = width - int(words[start].size()); // @10
            while (end < int(words.size()) && left > int(words[end].size())) { // @11
                left -= int(words[end].size()) + 1; // @12
                end += 1; // @13
            }
            vector<int> gaps = vector<int>(end - start - 1); // @15
            if (int(gaps.size()) > 0 && end < int(words.size())) { // @16
                for (int i = 0; i < left; ++i) { // @17
                    gaps[i % int(gaps.size())] += 1; // @18
                }
                left = 0; // @20
            }
            string line = string(); // @22
            line.append(words[start]); // @23
            for (int i = 0; i < int(gaps.size()); ++i) { // @24
                line.append(string(1 + gaps[i], ' ')); // @25
                line.append(words[start + i + 1]); // @26
            }
            line.append(string(left, ' ')); // @28
            result.push_back(line); // @29
            start = end; // @30
        }
        return result; // @32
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
