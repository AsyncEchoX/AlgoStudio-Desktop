class Solution {
public:
    int compress(vector<char>& letters) { // @5
        string out = string(); // @6
        int start = 0; // @7
        for (int i = 0; i < int(letters.size()); ++i) { // @8
            if (i + 1 < int(letters.size()) && letters[i] == letters[i + 1]) { // @9
                continue; // @10
            }
            out.push_back(letters[i]); // @12
            int count = i - start + 1; // @13
            if (count > 1) { // @14
                string digits = to_string(count); // @15
                for (char ch : digits) { // @16
                    out.push_back(ch); // @17
                }
            }
            start = i + 1; // @20
        }
        for (int i = 0; i < int(out.size()); ++i) { // @22
            letters[i] = out[i]; // @23
        }
        return int(out.size()); // @25
    }
};
%%
auto lettersText = in.line();
vector<char> letters(lettersText.begin(), lettersText.end());
in.check(1 <= int(letters.size()) && int(letters.size()) <= 100, "letters 长度应在 1 到 100 之间。"s);
for (char symbol : letters) {
    in.check(32 <= static_cast<int>(symbol) && static_cast<int>(symbol) <= 126, "请对照题目限定的字符范围输入。"s);
}
int size=s.compress(letters);
return vector<string>{to_string(size),string(letters.begin(),letters.begin()+size)};
