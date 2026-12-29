class Solution {
public:
    vector<vector<int>> findSubsequences(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<vector<int>> ans; // @7
        set<vector<int>> seen; // @8
        vector<vector<int>> paths; // @9
        paths.push_back({}); // @10
        for (int i = 0; i < n; ++i) { // @11
            int limit = int(paths.size()); // @12
            for (int j = 0; j < limit; ++j) { // @13
                vector<int> old = paths[j]; // @14
                bool fits = old.empty() || old.back() <= nums[i]; // @15
                if (fits) { // @16
                    vector<int> path = old; // @17
                    path.push_back(nums[i]); // @18
                    if (!seen.count(path)) { // @19
                        seen.insert(path); // @20
                        paths.push_back(path); // @21
                        if (path.size() >= 2) { // @22
                            ans.push_back(path); // @23
                        }
                    }
                }
            }
        }
        return ans; // @29
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,9);
for(int z:a) in.range(z,-100,100);
return s.findSubsequences(a);
