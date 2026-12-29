class Solution {
public:
    int kConcatenationMaxSum(const vector<int>& arr, int k) { // @5
        int n = int(arr.size()); // @6
        int mod = 1000000007; // @7
        int copies = min(2, k); // @8
        long long sum = 0; // @9
        long long ending = 0; // @10
        long long best = 0; // @11
        for (int p = 0; p < copies; ++p) { // @12
            for (int i = 0; i < n; ++i) { // @13
                if (p == 0) { // @14
                    sum += arr[i]; // @15
                }
                ending = max(0LL, ending + arr[i]); // @17
                best = max(best, ending); // @18
            }
        }
        if (k > 2 && sum > 0) { // @21
            best += (k - 2) * sum; // @22
        }
        return int(best % mod); // @24
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,-10000,10000);
int b=in.range(in.num(),1,100000);
return s.kConcatenationMaxSum(a, b);
