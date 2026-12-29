class Solution {
public:
    void sortStack(vector<int>& stack) { // @5
        vector<int> saved = vector<int>(); // @6
        int remain = int(stack.size()); // @7
        while (remain > 1) { // @8
            int best = stack.back(); // @9
            stack.pop_back(); // @10
            for (int i = 1; i < remain; ++i) { // @11
                int value = stack.back(); // @12
                stack.pop_back(); // @13
                if (value > best) { // @14
                    saved.push_back(best); // @15
                    best = value; // @16
                } else { // @17
                    saved.push_back(value); // @18
                }
            }
            stack.push_back(best); // @21
            while (int(saved.size()) > 0) { // @22
                stack.push_back(saved.back()); // @23
                saved.pop_back(); // @24
            }
            remain -= 1; // @26
        }
        return; // @28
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
