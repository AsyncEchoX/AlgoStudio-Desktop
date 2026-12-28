class Solution {
public:
    class MinStack { public: // @5
        vector<long long> diff; // @6
        long long low = 0; // @7
        void push(int x) { // @8
            if (diff.empty()) { // @9
                low = x; // @10
            }
            long long d = x - low; // @12
            diff.push_back(d); // @13
            if (d < 0) { // @14
                low = x; // @15
            }
        }
        void pop() { // @18
            long long d = diff.back(); diff.pop_back(); // @19
            if (d < 0) { // @20
                low -= d; // @21
            }
        }
        int top() { // @24
            long long d = diff.back(); // @25
            return (int) (d < 0 ? low : low + d); // @26
        }
        int getMin() { // @28
            return (int) low; // @29
        }
    };
    vector<int> simulate(const vector<string>& ops) { // @32
        MinStack st; // @33
        vector<int> ans; // @34
        for (int i = 0; i < int(ops.size()); i++) { // @35
            const string& op = ops[i]; // @36
            if (op == "pop") { // @37
                st.pop(); // @38
            } else if (op == "top") { // @39
                ans.push_back(st.top()); // @40
            } else if (op == "min") { // @41
                ans.push_back(st.getMin()); // @42
            } else { // @43
                st.push(stoi(op)); // @44
            }
        }
        return ans; // @47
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
