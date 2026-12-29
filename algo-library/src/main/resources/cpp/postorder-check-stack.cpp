class Solution {
public:
    bool verifyPostorder(vector<int>& order) { // @5
        long long upper = 2147483648LL; // @6
        vector<int> stack = vector<int>(); // @7
        for (int i = int(order.size()) - 1; i > -1; --i) { // @8
            int x = order[i]; // @9
            if (x >= upper) { // @10
                return false; // @11
            }
            while (int(stack.size()) > 0 && x < stack.back()) { // @13
                upper = stack.back(); // @14
                stack.pop_back(); // @15
            }
            stack.push_back(x); // @17
        }
        return true; // @19
    }
};
%%
auto order = in.ints();
in.check(int(order.size()) <= 48, "最多输入 48 项。"s);
unordered_set<int> distinctIn = unordered_set<int>();
for (int xIn : order) {
    distinctIn.insert(xIn);
}
in.check(int(distinctIn.size()) == int(order.size()), "序列中的值不能重复。"s);
return s.verifyPostorder(order);
