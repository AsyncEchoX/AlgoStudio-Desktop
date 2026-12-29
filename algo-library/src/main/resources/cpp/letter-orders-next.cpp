class Solution {
public:
    vector<string> permutation(const string& text) { // @5
        vector<char> letters = vector<char>(text.begin(), text.end()); // @6
        sort(letters.begin(), letters.end()); // @7
        vector<string> result = vector<string>(); // @8
        while (true) { // @9
            result.push_back(string(letters.begin(), letters.end())); // @10
            int i = int(letters.size()) - 2; // @11
            while (i >= 0 && letters[i] >= letters[i + 1]) { // @12
                i -= 1; // @13
            }
            if (i < 0) { // @15
                break; // @16
            }
            int j = int(letters.size()) - 1; // @18
            while (letters[j] <= letters[i]) { // @19
                j -= 1; // @20
            }
            char temp = letters[i]; // @22
            letters[i] = letters[j]; // @23
            letters[j] = temp; // @24
            int left = i + 1; // @25
            int right = int(letters.size()) - 1; // @26
            while (left < right) { // @27
                temp = letters[left]; // @28
                letters[left] = letters[right]; // @29
                letters[right] = temp; // @30
                left += 1; // @31
                right -= 1; // @32
            }
        }
        return result; // @35
    }
};
%%
auto text = in.line();
in.check(1 <= int(text.size()) && int(text.size()) <= 6, "text 长度应在 1 到 6 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.permutation(text);
