class Solution {
public:
    int sumOddLengthSubarrays(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        int total = 0; // @7
        vector<int> count(2); // @8
        vector<int> sums(2); // @9
        count[0] = 1; // @10
        int prefix = 0; // @11
        for (int end = 1; end <= n; ++end) { // @12
            prefix += arr[end - 1]; // @13
            int side = end % 2; // @14
            int other = 1 - side; // @15
            total += prefix * count[other] - sums[other]; // @16
            ++count[side]; // @17
            sums[side] += prefix; // @18
        }
        return total; // @20
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,1,1000);
return s.sumOddLengthSubarrays(a);
