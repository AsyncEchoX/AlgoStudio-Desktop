class Solution {
public:
    int kConcatenationMaxSum(const vector<int>& arr, int k) { // @5
        int n = int(arr.size()); // @6
        int mod = 1000000007; // @7
        vector<long long> block(4); // @8
        for (int i = 0; i < n; ++i) { // @9
            block[0] += arr[i]; // @10
            block[1] = max(block[1], block[0]); // @11
            block[2] = max(0LL, block[2] + arr[i]); // @12
            block[3] = max(block[3], block[2]); // @13
        }
        vector<long long> acc(4); // @15
        while (k > 0) { // @16
            int first = k % 2 == 1 ? 0 : 1; // @17
            for (int phase = first; phase <= 1; ++phase) { // @18
                const auto& left = phase == 0 ? acc : block; // @19
                vector<long long> next(4); // @20
                next[0] = left[0] + block[0]; // @21
                next[1] = max(left[1], left[0] + block[1]); // @22
                next[2] = max(block[2], block[0] + left[2]); // @23
                next[3] = max(max(left[3], block[3]), left[2] + block[1]); // @24
                if (phase == 0) { // @25
                    acc = next; // @26
                } else { // @27
                    block = next; // @28
                }
            }
            k /= 2; // @31
        }
        long long best = acc[3]; // @33
        return int(best % mod); // @34
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,-10000,10000);
int b=in.range(in.num(),1,100000);
return s.kConcatenationMaxSum(a, b);
