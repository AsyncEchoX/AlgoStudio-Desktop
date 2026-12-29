class Solution {
public:
    class MinStack { public: // @5
        vector<pair<int,int>> st; // @6
        void push(int x) { // @7
            int low = st.empty() ? x : min(x, st.back().second); // @8
            st.emplace_back(x, low); // @9
        }
        void pop() { // @11
            st.pop_back(); // @12
        }
        int top() { // @14
            return st.back().first; // @15
        }
        int getMin() { // @17
            return st.back().second; // @18
        }
    };
    vector<int> simulate(const vector<string>& ops) { // @21
        MinStack st; // @22
        vector<int> ans; // @23
        for (int i = 0; i < int(ops.size()); i++) { // @24
            const string& op = ops[i]; // @25
            if (op == "pop") { // @26
                st.pop(); // @27
            } else if (op == "top") { // @28
                ans.push_back(st.top()); // @29
            } else if (op == "min") { // @30
                ans.push_back(st.getMin()); // @31
            } else { // @32
                st.push(stoi(op)); // @33
            }
        }
        return ans; // @36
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
