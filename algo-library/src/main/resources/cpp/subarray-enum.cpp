class Solution {
public:
    int subarraySum(vector<int>& a, int k) { // @5
        int ans = 0; // @6
        for (int l = 0; l < int(a.size()); l++) { // @7
            long long sum = 0; // @8
            for (int r = l; r < int(a.size()); r++) { // @9
                sum += a[r]; // @10
                if (sum == k) { // @11
                    ans++; // @12
                }
            }
        }
        return ans; // @16
    }
};
%%
auto a = in.ints();
return s.subarraySum(a, in.num());
