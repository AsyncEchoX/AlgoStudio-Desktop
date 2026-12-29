class Solution {
public:
    vector<vector<int>> findSubsequences(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<vector<int>> ans; // @7
        set<vector<int>> seen; // @8
        for (int mask = 1; mask < (1 << n); ++mask) { // @9
            vector<int> path; // @10
            bool ok = true; // @11
            for (int i = 0; i < n; ++i) { // @12
                if ((mask & (1 << i)) != 0) { // @13
                    if (!path.empty() && path.back() > nums[i]) { // @14
                        ok = false; // @15
                    }
                    path.push_back(nums[i]); // @17
                }
            }
            bool valid = ok && path.size() >= 2; // @20
            if (valid && !seen.count(path)) { // @21
                seen.insert(path); // @22
                ans.push_back(path); // @23
            }
        }
        return ans; // @26
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,9);
for(int z:a) in.range(z,-100,100);
return s.findSubsequences(a);
