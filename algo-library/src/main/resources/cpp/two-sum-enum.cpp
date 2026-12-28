class Solution {
public:
    vector<int> twoSum(const vector<int>& a, int target) { // @5
        for (int i = 1; i < int(a.size()); i++) { // @6
            for (int j = 0; j < i; j++) { // @7
                long long sum = 1LL*a[i] + a[j]; // @8
                if (sum == target) { // @9
                    return {j, i}; // @10
                }
            }
        }
        return {}; // @14
    }
};
%%
auto a = in.ints();
return s.twoSum(a, in.num());
