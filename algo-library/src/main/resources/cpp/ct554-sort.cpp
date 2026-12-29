class Solution {
public:
    bool containsDuplicate(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> a = nums; // @7
        sort(a.begin(), a.end()); // @8
        for (int i = 1; i < n; ++i) { // @9
            if (a[i] == a[i-1]) { // @10
                return true; // @11
            }
        }
        return false; // @14
    }
};
%%
auto a = in.ints();
in.range(int(a.size()), 1, 64);
return s.containsDuplicate(a);
