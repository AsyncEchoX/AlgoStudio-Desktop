class Solution {
public:
    bool splitArraySameAverage(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            total += nums[i]; // @9
        }
        int limit = n / 2; // @11
        vector<unordered_set<int>> sums; // @12
        for (int k = 0; k <= limit; ++k) { // @13
            sums.emplace_back(); // @14
        }
        sums[0].insert(0); // @16
        for (int i = 0; i < n; ++i) { // @17
            int x = nums[i]; // @18
            for (int k = min(limit, i + 1); k >= 1; --k) { // @19
                int before = int(sums[k].size()); // @20
                for (int old : sums[k - 1]) { // @21
                    sums[k].insert(old + x); // @22
                }
                int added = int(sums[k].size()) - before; // @24
            }
        }
        for (int k = 1; k <= limit; ++k) { // @27
            int target = total * k; // @28
            if (target % n == 0 && sums[k].contains(target / n)) { // @29
                return true; // @30
            }
        }
        return false; // @33
    }
};
%%
auto a=in.ints();
in.range(int(a.size()),1,14);
for(int x:a) in.range(x,0,10000);
return s.splitArraySameAverage(a);
