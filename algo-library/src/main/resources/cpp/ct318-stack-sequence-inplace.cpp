class Solution {
public:
    bool validateStackSequences(vector<int>& pushed, vector<int>& popped) { // @5
        int size = 0; // @6
        int j = 0; // @7
        for (int i = 0; i < int(pushed.size()); ++i) { // @8
            int value = pushed[i]; // @9
            pushed[size] = value; // @10
            size += 1; // @11
            while (size > 0 && pushed[size - 1] == popped[j]) { // @12
                size -= 1; // @13
                j += 1; // @14
            }
        }
        return size == 0; // @17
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
