class Solution {
public:
    string removeDuplicates(const string& text, int k) { // @5
        vector<char> stack = vector<char>(); // @6
        vector<int> counts = vector<int>(); // @7
        for (char ch : text) { // @8
            if (int(stack.size()) > 0 && stack.back() == ch) { // @9
                int pos = int(counts.size()) - 1; // @10
                counts[pos] += 1; // @11
            } else { // @12
                stack.push_back(ch); // @13
                counts.push_back(1); // @14
            }
            if (counts.back() == k) { // @16
                stack.pop_back(); // @17
                counts.pop_back(); // @18
            }
        }
        string out = string(); // @21
        for (int i = 0; i < int(stack.size()); ++i) { // @22
            out.append(string(counts[i], stack[i])); // @23
        }
        return out; // @25
    }
};
%%
auto text = in.line();
auto k = in.num();
in.check(0 <= int(text.size()) && int(text.size()) <= 64, "text 长度应在 0 到 64 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(2 <= k && k <= 100, "k 取值为 2 至 100。"s);
return s.removeDuplicates(text, k);
