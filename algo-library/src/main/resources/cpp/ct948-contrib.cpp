class Solution {
public:
    int sumOddLengthSubarrays(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        int total = 0; // @7
        for (int i = 0; i < n; ++i) { // @8
            int left = i + 1; // @9
            int right = n - i; // @10
            int times = (left * right + 1) / 2; // @11
            total += arr[i] * times; // @12
        }
        return total; // @14
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,1,1000);
return s.sumOddLengthSubarrays(a);
