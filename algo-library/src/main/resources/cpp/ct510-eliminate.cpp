class Solution {
public:
    string originalDigits(const string& s) { // @5
        vector<int> freq(26); // @6
        for (int i = 0; i < int(s.size()); ++i) { // @7
            int index = s[i] - 'a'; // @8
            ++freq[index]; // @9
        }
        vector<int> count(10); // @11
        fill(count.begin(), count.end(), -1); // @12
        vector<string> words = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}; // @13
        vector<int> owners(26); // @14
        for (const string& word : words) { // @15
            for (char ch : word) { // @16
                ++owners[ch - 'a']; // @17
            }
        }
        for (int step = 0; step < 10; ++step) { // @20
            int digit = 0; // @21
            while (digit < 10) { // @22
                if (count[digit] < 0) { // @23
                    for (char ch : words[digit]) { // @24
                        int index = ch - 'a'; // @25
                        if (owners[index] == 1) { // @26
                            count[digit] = max(0, freq[index]); // @27
                            break; // @28
                        }
                    }
                    if (count[digit] >= 0) { // @31
                        break; // @32
                    }
                }
                ++digit; // @35
            }
            for (char ch : words[digit]) { // @37
                int index = ch - 'a'; // @38
                freq[index] -= count[digit]; // @39
                --owners[index]; // @40
            }
        }
        string out; // @43
        for (int d = 0; d < 10; ++d) { // @44
            for (int i = 0; i < count[d]; ++i) { // @45
                out.push_back(char('0' + d)); // @46
            }
        }
        return out; // @49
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
