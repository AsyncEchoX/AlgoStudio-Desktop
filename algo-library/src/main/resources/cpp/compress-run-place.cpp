class Solution {
public:
    int compress(vector<char>& letters) { // @5
        int read = 0; // @6
        int write = 0; // @7
        while (read < int(letters.size())) { // @8
            int start = read; // @9
            char ch = letters[read]; // @10
            while (read < int(letters.size()) && letters[read] == ch) { // @11
                read += 1; // @12
            }
            letters[write] = ch; // @14
            write += 1; // @15
            int count = read - start; // @16
            if (count > 1) { // @17
                int power = 1; // @18
                while (power <= count / 10) { // @19
                    power *= 10; // @20
                }
                while (power > 0) { // @22
                    letters[write] = char(static_cast<int>('0') + count / power % 10); // @23
                    write += 1; // @24
                    power /= 10; // @25
                }
            }
        }
        return write; // @29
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
