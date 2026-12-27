class Solution {
public:
    class MinStack { // @5 数据栈与最小值栈保持相同高度
        vector<int> data; // @6
        vector<int> mins; // @7
    public:
        void push(int x) { // @9
            data.push_back(x); // @10
            int low = mins.empty() ? x : min(x, mins.back()); // @11
            mins.push_back(low); // @12
        }
        void pop() { // @15
            data.pop_back(); // @16
            mins.pop_back(); // @17
        }
        int top() const { // @20
            return data.back(); // @21
        }
        int getMin() const { // @24
            return mins.back(); // @25
        }
    };

    vector<int> simulate(const vector<string>& ops) { // @29
        MinStack stack; // @30
        vector<int> ans; // @31
        for (int i = 0; i < int(ops.size()); ++i) { // @32
            const string& op = ops[i]; // @33
            if (op == "pop") stack.pop(); // @34,35 遇到弹出指令，同步移除两栈的栈顶
            else if (op == "top") { // @36
                ans.push_back(stack.top()); // @37
            } else if (op == "min") { // @39
                ans.push_back(stack.getMin()); // @40
            } else stack.push(stoi(op)); // @42 已验证为整数，转换并压入数据栈
        }
        return ans; // @46
    }
};
%%
auto ops = in.words();
int depth = 0;
for (const auto& op : ops) {
    if (op == "pop" || op == "top" || op == "min") {
        in.check(depth > 0, "空栈不能执行 " + op);
        if (op == "pop") --depth;
    } else {
        in.integer(op);
        ++depth;
    }
}
return s.simulate(ops);
