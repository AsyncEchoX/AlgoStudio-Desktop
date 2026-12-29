class Solution {
public:
    vector<int> findSubstring(const string& text, vector<string>& words) { // @5
        int width = int(words[0].size()); // @6
        unordered_map<string, int> need = unordered_map<string, int>(); // @7
        for (const auto& word : words) { // @8
            need[word] = (need.contains(word) ? need.at(word) : 0) + 1; // @9
        }
        vector<bool> hit = vector<bool>(int(text.size())); // @11
        for (int start = 0; start < width; ++start) { // @12
            int left = start; // @13
            int right = start; // @14
            unordered_map<string, int> freq = unordered_map<string, int>(); // @15
            while (right + width <= int(text.size())) { // @16
                string word = text.substr(right, (right + width) - right); // @17
                right += width; // @18
                if (!need.contains(word)) { // @19
                    freq.clear(); // @20
                    left = right; // @21
                    continue; // @22
                }
                freq[word] = (freq.contains(word) ? freq.at(word) : 0) + 1; // @24
                while (freq[word] > need[word]) { // @25
                    string drop = text.substr(left, (left + width) - left); // @26
                    freq[drop] -= 1; // @27
                    left += width; // @28
                }
                if (right - left == int(words.size()) * width) { // @30
                    hit[left] = true; // @31
                }
            }
        }
        vector<int> answer = vector<int>(); // @35
        for (int i = 0; i < int(text.size()); ++i) { // @36
            if (bool(hit[i])) { // @37
                answer.push_back(i); // @38
            }
        }
        return answer; // @41
    }
};
%%
auto text = in.line();
auto words = in.words();
in.check(0 <= int(text.size()) && int(text.size()) <= 58, "text 长度应在 0 到 58 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(1 <= int(words.size()) && int(words.size()) <= 8, "请输入 1 至 8 个单词。"s);
for (const auto& token : words) {
    in.check((1 <= int(token.size()) && int(token.size()) <= 8) && int(token.size()) == int(words[0].size()), "单词非空且长度相等，最多 8 个字母。"s);
    for (char sym : token) {
        in.check('a' <= sym && sym <= 'z', "请使用小写字母。"s);
    }
}
return s.findSubstring(text, words);
