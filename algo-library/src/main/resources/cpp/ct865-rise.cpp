class Solution {
public:
    int minNumberOperations(const vector<int>& target) { // @5
        int n = int(target.size()); // @6
        int total = 0; // @7
        int prev = 0; // @8
        for (int i = 0; i < n; ++i) { // @9
            int add = max(0, target[i] - prev); // @10
            total += add; // @11
            prev = target[i]; // @12
        }
        return total; // @14
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,1,100000);
return s.minNumberOperations(a);
