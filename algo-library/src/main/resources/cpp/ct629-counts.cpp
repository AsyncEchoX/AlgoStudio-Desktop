class Solution {
public:
    int findLHS(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int best = 0; // @7
        unordered_map<int, int> count; // @8
        for (int i = 0; i < n; ++i) { // @9
            int x = nums[i]; // @10
            ++count[x]; // @11
        }
        for (int x : nums) { // @13
            int next = count.count(x + 1) ? count.at(x + 1) : 0; // @14
            if (next > 0) { // @15
                best = max(best, count.at(x) + next); // @16
            }
        }
        return best; // @19
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,60);
for(int z:a) in.range(z,-1000000000,1000000000);
return s.findLHS(a);
