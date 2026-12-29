class Solution {
public:
    int minNumberOperations(const vector<int>& target) { // @5
        int n = int(target.size()); // @6
        int total = 0; // @7
        vector<array<int, 3>> stack; // @8
        stack.push_back({0, n, 0}); // @9
        while (!stack.empty()) { // @10
            auto task = stack.back(); stack.pop_back(); // @11
            int l = task[0]; // @12
            int r = task[1]; // @13
            int p = l; // @14
            for (int j = l + 1; j < r; ++j) { // @15
                if (target[j] < target[p]) { // @16
                    p = j; // @17
                }
            }
            int add = target[p] - task[2]; // @20
            total += add; // @21
            if (l < p) { // @22
                stack.push_back({l, p, target[p]}); // @23
            }
            if (p + 1 < r) { // @25
                stack.push_back({p + 1, r, target[p]}); // @26
            }
        }
        return total; // @29
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,100000);
return s.minNumberOperations(a);
