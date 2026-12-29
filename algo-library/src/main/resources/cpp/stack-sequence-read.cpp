class Solution {
public:
    bool validateStackSequences(vector<int>& pushed, vector<int>& popped) { // @5
        vector<int> stack = vector<int>(); // @6
        int i = 0; // @7
        for (int target : popped) { // @8
            while (i < int(pushed.size()) && (int(stack.size()) == 0 || stack.back() != target)) { // @9
                stack.push_back(pushed[i]); // @10
                i += 1; // @11
            }
            if (int(stack.size()) == 0 || stack.back() != target) { // @13
                return false; // @14
            }
            stack.pop_back(); // @16
        }
        return true; // @18
    }
};
%%
auto pushed = in.ints();
auto popped = in.ints();
in.check(int(pushed.size()) == int(popped.size()) && int(pushed.size()) <= 64, "两行要等长且最多 64 项。"s);
unordered_set<int> items = unordered_set<int>();
for (int xIn : pushed) {
    items.insert(xIn);
}
in.check(int(items.size()) == int(pushed.size()), "压入的数字不能重复。"s);
for (int yIn : popped) {
    in.check(items.contains(yIn), "弹出序列必须是压入序列的排列。"s);
    items.erase(yIn);
}
return s.validateStackSequences(pushed, popped);
