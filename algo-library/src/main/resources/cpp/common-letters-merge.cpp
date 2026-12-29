class Solution {
public:
    vector<string> commonChars(vector<string>& words) { // @5
        string current = [&] { auto key = words[0]; sort(key.begin(), key.end()); return key; }(); // @6
        for (int p = 1; p < int(words.size()); ++p) { // @7
            string other = [&] { auto key = words[p]; sort(key.begin(), key.end()); return key; }(); // @8
            string common = string(); // @9
            int i = 0; // @10
            int j = 0; // @11
            while (i < int(current.size()) && j < int(other.size())) { // @12
                if (current[i] == other[j]) { // @13
                    common.push_back(current[i]); // @14
                    i += 1; // @15
                    j += 1; // @16
                } else { // @17
                    if (current[i] < other[j]) { // @18
                        i += 1; // @19
                    } else { // @20
                        j += 1; // @21
                    }
                }
            }
            current = common; // @25
            if (int(current.size()) == 0) { // @26
                break; // @27
            }
        }
        vector<string> result = vector<string>(); // @30
        for (char ch : current) { // @31
            result.push_back(string(1, ch)); // @32
        }
        return result; // @34
    }
};
%%
auto words = in.words();
in.check(1 <= int(words.size()) && int(words.size()) <= 10, "请输入 1 至 10 个单词。"s);
for (const auto& wordIn : words) {
    in.check(1 <= int(wordIn.size()) && int(wordIn.size()) <= 20, "单词的长度在 1 至 20 之间。"s);
    for (char chIn : wordIn) {
        in.check('a' <= chIn && chIn <= 'z', "单词只含小写英文字母。"s);
    }
}
return s.commonChars(words);
