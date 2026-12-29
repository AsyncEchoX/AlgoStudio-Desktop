class Solution {
public:
    string removeDuplicates(string text) { // @5
        bool changed = true; // @6
        while (changed) { // @7
            changed = false; // @8
            string out = string(); // @9
            int i = 0; // @10
            while (i < int(text.size())) { // @11
                if (i + 1 < int(text.size()) && text[i] == text[i + 1]) { // @12
                    changed = true; // @13
                    i += 2; // @14
                } else { // @15
                    out.push_back(text[i]); // @16
                    i += 1; // @17
                }
            }
            text = out; // @20
        }
        return text; // @22
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.removeDuplicates(text);
