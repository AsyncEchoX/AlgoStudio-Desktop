class Solution {
public:
    vector<string> permutation(const string& text) { // @5
        vector<char> letters = vector<char>(text.begin(), text.end()); // @6
        sort(letters.begin(), letters.end()); // @7
        vector<bool> used = vector<bool>(int(text.size())); // @8
        string path = string(); // @9
        vector<string> result = vector<string>(); // @10
        arrange(letters, used, path, result); // @11
        return result; // @12
    }

    void arrange(vector<char>& letters, vector<bool>& used, string& path, vector<string>& result) { // @15
        if (int(path.size()) == int(letters.size())) { // @16
            result.push_back(path); // @17
            return; // @18
        }
        for (int i = 0; i < int(letters.size()); ++i) { // @20
            if (bool(used[i])) { // @21
                continue; // @22
            }
            if (i > 0 && letters[i] == letters[i - 1] && !bool(used[i - 1])) { // @24
                continue; // @25
            }
            used[i] = true; // @27
            path.push_back(letters[i]); // @28
            arrange(letters, used, path, result); // @29
            path.pop_back(); // @30
            used[i] = false; // @31
        }
        return; // @33
    }
};
%%
auto text = in.line();
in.check(1 <= int(text.size()) && int(text.size()) <= 6, "text 长度应在 1 到 6 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.permutation(text);
