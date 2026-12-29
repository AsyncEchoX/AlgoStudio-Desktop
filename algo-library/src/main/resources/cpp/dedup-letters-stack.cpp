class Solution {
public:
    string removeDuplicateLetters(const string& text) { // @5
        vector<int> remaining = vector<int>(26); // @6
        vector<bool> used = vector<bool>(26); // @7
        for (char ch : text) { // @8
            remaining[ch - 'a'] += 1; // @9
        }
        string stack = string(); // @11
        for (char ch : text) { // @12
            int idx = ch - 'a'; // @13
            remaining[idx] -= 1; // @14
            if (bool(used[idx])) { // @15
                continue; // @16
            }
            while (int(stack.size()) > 0) { // @18
                char last = stack[int(stack.size()) - 1]; // @19
                bool stopPopping = last <= ch || remaining[last - 'a'] == 0; // @20
                if (stopPopping) { // @21
                    break; // @22
                }
                stack.pop_back(); // @24
                used[last - 'a'] = false; // @25
            }
            stack.push_back(ch); // @27
            used[idx] = true; // @28
        }
        return stack; // @30
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 60, "text 长度应在 0 到 60 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.removeDuplicateLetters(text);
