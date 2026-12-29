class Solution {
public:
    int numOfSubarrays(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        int mod = 1000000007; // @7
        int odd = 0; // @8
        int even = 0; // @9
        int total = 0; // @10
        for (int i = 0; i < n; ++i) { // @11
            if ((arr[i] & 1) == 1) { // @12
                int old = odd; // @13
                odd = even + 1; // @14
                even = old; // @15
            } else { // @16
                ++even; // @17
            }
            total = (total + odd) % mod; // @19
        }
        return total; // @21
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,1,100);
return s.numOfSubarrays(a);
