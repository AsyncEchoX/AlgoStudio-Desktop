class Solution {
public:
    int evalRPN(vector<string>& tokens) { // @5
        vector<int> stack = vector<int>(); // @6
        for (const auto& token : tokens) { // @7
            if (token != "+"s && token != "-"s && token != "*"s && token != "/"s) { // @8
                stack.push_back(stoi(token)); // @9
                continue; // @10
            }
            int b = stack.back(); // @12
            stack.pop_back(); // @13
            int a = stack.back(); // @14
            stack.pop_back(); // @15
            if (token == "+"s) { // @16
                stack.push_back(a + b); // @17
            }
            if (token == "-"s) { // @19
                stack.push_back(a - b); // @20
            }
            if (token == "*"s) { // @22
                stack.push_back(a * b); // @23
            }
            if (token == "/"s) { // @25
                stack.push_back(a / b); // @26
            }
        }
        return stack.back(); // @29
    }
};
%%
auto tokens = in.words();
in.check(1 <= int(tokens.size()) && int(tokens.size()) <= 63, "表达式应为 1 至 63 个词元。"s);
vector<long long> numsIn = vector<long long>();
for (const auto& tokenIn : tokens) {
    if (tokenIn == "+"s || tokenIn == "-"s || tokenIn == "*"s || tokenIn == "/"s) {
        in.check(int(numsIn.size()) >= 2, "操作符前缺少操作数。"s);
        long long rightIn = numsIn.back();
        numsIn.pop_back();
        long long leftIn = numsIn.back();
        numsIn.pop_back();
        long long resultIn = leftIn + rightIn;
        if (tokenIn == "-"s) {
            resultIn = leftIn - rightIn;
        }
        if (tokenIn == "*"s) {
            resultIn = leftIn * rightIn;
        }
        if (tokenIn == "/"s) {
            in.check(rightIn != 0, "除数不能为零。"s);
            resultIn = leftIn / rightIn;
        }
        in.check(-2147483648LL <= resultIn && resultIn <= 2147483647, "中间值超出 32 位整数范围。"s);
        numsIn.push_back(resultIn);
    } else {
        numsIn.push_back(in.integer(tokenIn));
    }
}
in.check(int(numsIn.size()) == 1, "结束时应恰好剩一个结果。"s);
return s.evalRPN(tokens);
