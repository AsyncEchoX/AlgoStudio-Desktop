class Solution {
public:
    int findShortestSubArray(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int degree = 0; // @7
        int best = n; // @8
        unordered_map<int, int> first; // @9
        unordered_map<int, int> count; // @10
        for (int i = 0; i < n; ++i) { // @11
            int x = nums[i]; // @12
            first.emplace(x, i); // @13
            int hits = ++count[x]; // @14
            int span = i - first.at(x) + 1; // @15
            if (hits > degree) { // @16
                degree = hits; // @17
                best = span; // @18
            }
            if (hits == degree && span < best) { // @20
                best = span; // @21
            }
        }
        return best; // @24
    }
};
%%
auto a = in.ints();
in.range(int(a.size()), 1, 64);
for (int x : a) in.range(x, 0, 49999);
return s.findShortestSubArray(a);
