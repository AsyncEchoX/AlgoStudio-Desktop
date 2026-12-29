class Solution {
public:
    void sortStack(vector<int>& stack) { // @5
        vector<int> saved = vector<int>(); // @6
        while (int(stack.size()) > 0) { // @7
            int value = stack.back(); // @8
            stack.pop_back(); // @9
            while (int(saved.size()) > 0 && saved.back() > value) { // @10
                stack.push_back(saved.back()); // @11
                saved.pop_back(); // @12
            }
            saved.push_back(value); // @14
        }
        while (int(saved.size()) > 0) { // @16
            stack.push_back(saved.back()); // @17
            saved.pop_back(); // @18
        }
        return; // @20
    }
};
%%
auto stack=in.ints();
reverse(stack.begin(),stack.end());
in.check(0 <= int(stack.size()) && int(stack.size()) <= 24, "stack 长度应在 0 到 24 之间。"s);
for (int item : stack) {
    in.check(-2147483648LL <= item && item <= 2147483647, "stack 每个值应在 -2147483648 至 2147483647 之间。"s);
}
s.sortStack(stack); reverse(stack.begin(),stack.end()); return stack;
