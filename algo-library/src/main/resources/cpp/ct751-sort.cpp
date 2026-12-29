class Solution {
public:
    int minIncrementForUnique(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> a = nums; // @7
        sort(a.begin(), a.end()); // @8
        int next = 0; // @9
        int total = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            int value = max(a[i], next); // @12
            total += value - a[i]; // @13
            next = value + 1; // @14
        }
        return total; // @16
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
for(int z:a) in.range(z,0,100);
return s.minIncrementForUnique(a);
