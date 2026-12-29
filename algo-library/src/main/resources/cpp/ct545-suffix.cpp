class Solution {
public:
    int findShortestSubArray(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        int degree = 0; // @7
        int best = n; // @8
        for (int left = 0; left < n; ++left) { // @9
            int last = left; // @10
            int hits = 1; // @11
            for (int right = left + 1; right < n; ++right) { // @12
                if (nums[left] == nums[right]) { // @13
                    ++hits; // @14
                    last = right; // @15
                }
            }
            int span = last - left + 1; // @18
            if (hits > degree) { // @19
                degree = hits; // @20
                best = span; // @21
            }
            if (hits == degree && span < best) { // @23
                best = span; // @24
            }
        }
        return best; // @27
    }
};
%%
auto a = in.ints();
in.range(int(a.size()), 1, 64);
for (int x : a) in.range(x, 0, 49999);
return s.findShortestSubArray(a);
