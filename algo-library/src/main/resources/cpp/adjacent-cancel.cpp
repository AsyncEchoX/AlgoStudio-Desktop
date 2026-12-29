class Solution {
public:
    string removeDuplicates(const string& text) { // @5
        string stack = string(); // @6
        for (char ch : text) { // @7
            if (int(stack.size()) > 0 && stack[int(stack.size()) - 1] == ch) { // @8
                stack.pop_back(); // @9
            } else { // @10
                stack.push_back(ch); // @11
            }
        }
        return stack; // @14
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.removeDuplicates(text);
