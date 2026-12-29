class Solution {
public:
    vector<double> medians(vector<int>& nums) { // @5
        vector<int> ordered = vector<int>(); // @6
        vector<double> ans = vector<double>(); // @7
        for (int num : nums) { // @8
            int left = 0; // @9
            int right = int(ordered.size()); // @10
            while (left < right) { // @11
                int mid = (left + right) / 2; // @12
                if (ordered[mid] < num) { // @13
                    left = mid + 1; // @14
                } else { // @15
                    right = mid; // @16
                }
            }
            ordered.insert(ordered.begin() + left, num); // @19
            int n = int(ordered.size()); // @20
            long long total = static_cast<long long>(ordered[(n - 1) / 2]) + ordered[n / 2]; // @21
            ans.push_back(total / 2.0); // @22
        }
        return ans; // @24
    }
};
%%
auto nums = in.ints();
return s.medians(nums);
