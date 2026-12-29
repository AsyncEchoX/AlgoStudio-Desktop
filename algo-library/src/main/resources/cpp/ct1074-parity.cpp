class Solution {
public:
    int numOfSubarrays(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        int mod = 1000000007; // @7
        int bit = 0; // @8
        long long odd = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            bit ^= arr[i] & 1; // @11
            odd += bit; // @12
        }
        long long even = n + 1 - odd; // @14
        return int(even * odd % mod); // @15
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,1,100);
return s.numOfSubarrays(a);
