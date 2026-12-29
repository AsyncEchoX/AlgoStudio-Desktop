class Solution {
public:
    string originalDigits(const string& s) { // @5
        vector<int> freq(26); // @6
        for (int i = 0; i < int(s.size()); ++i) { // @7
            int index = s[i] - 'a'; // @8
            ++freq[index]; // @9
        }
        vector<int> count(10); // @11
        count[0] = freq['z' - 'a']; // @12
        count[2] = freq['w' - 'a']; // @13
        count[4] = freq['u' - 'a']; // @14
        count[6] = freq['x' - 'a']; // @15
        count[8] = freq['g' - 'a']; // @16
        count[3] = freq['h' - 'a'] - count[8]; // @17
        count[5] = freq['f' - 'a'] - count[4]; // @18
        count[7] = freq['s' - 'a'] - count[6]; // @19
        count[1] = freq['o' - 'a'] - count[0] - count[2] - count[4]; // @20
        count[9] = freq['i' - 'a'] - count[5] - count[6] - count[8]; // @21
        string out; // @22
        for (int d = 0; d < 10; ++d) { // @23
            for (int i = 0; i < count[d]; ++i) { // @24
                out.push_back(char('0' + d)); // @25
            }
        }
        return out; // @28
    }
};
%%
auto text = in.line();
in.check(!text.empty() && text.size() <= 100, "请输入 1 至 100 个小写英文字母。");
vector<int> bag(26);
for (char ch : text) {
    in.check('a' <= ch && ch <= 'z', "需要小写英文字母。");
    ++bag[ch - 'a'];
}
auto digits = s.originalDigits(text);
vector<string> words = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"};
for (char d : digits) for (char ch : words[d - '0']) --bag[ch - 'a'];
for (int x : bag) in.check(x == 0, "字母无法组成完整的英文数字。");
return digits;
