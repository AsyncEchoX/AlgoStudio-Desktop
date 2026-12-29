class Solution {
public:
    string removeKdigits(const string& num, int k) { // @5
        if (k == int(num.size())) { // @6
            return "0"s; // @7
        }
        string stack = string(); // @9
        for (char ch : num) { // @10
            while (k > 0 && int(stack.size()) > 0 && stack[int(stack.size()) - 1] > ch) { // @11
                stack.pop_back(); // @12
                k -= 1; // @13
            }
            stack.push_back(ch); // @15
        }
        while (k > 0) { // @17
            stack.pop_back(); // @18
            k -= 1; // @19
        }
        int pos = 0; // @21
        while (pos < int(stack.size()) && stack[pos] == '0') { // @22
            pos += 1; // @23
        }
        string text = stack; // @25
        return pos == int(text.size()) ? "0"s : text.substr(pos, (int(text.size())) - pos); // @26
    }
};
%%
auto num = in.line();
auto k = in.num();
in.check(1 <= int(num.size()) && int(num.size()) <= 64, "num 长度应在 1 到 64 之间。"s);
for (char symbol : num) {
    in.check("0123456789"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
in.check(0 <= k && k <= int(num.size()), "删除数不能超过数字串长度。"s);
return s.removeKdigits(num, k);
