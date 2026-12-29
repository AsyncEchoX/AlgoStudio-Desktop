class Solution {
public:
    int countRangeSum(const vector<int>& nums, int lower, int upper) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        vector<long long> prefix(n + 1); // @8
        for (int i = 0; i < n; ++i) { // @9
            prefix[i + 1] = prefix[i] + nums[i]; // @10
        }
        vector<long long> keys = prefix; // @12
        sort(keys.begin(), keys.end()); // @13
        vector<int> bit(n + 2); // @14
        for (int r = 0; r <= n; ++r) { // @15
            long long s = prefix[r]; // @16
            for (int mode = 0; mode < 3; ++mode) { // @17
                long long bound = s; // @18
                if (mode == 0) { // @19
                    bound = s - lower + 1; // @20
                }
                if (mode == 1) { // @22
                    bound = s - upper; // @23
                }
                int lo = 0; // @25
                int hi = n + 1; // @26
                while (lo < hi) { // @27
                    int mid = (lo + hi) / 2; // @28
                    if (keys[mid] < bound) { // @29
                        lo = mid + 1; // @30
                    } else { // @31
                        hi = mid; // @32
                    }
                }
                if (mode < 2) { // @35
                    int p = lo; // @36
                    int count = 0; // @37
                    while (p > 0) { // @38
                        count += bit[p]; // @39
                        p -= p & -p; // @40
                    }
                    total += mode == 0 ? count : -count; // @42
                } else { // @43
                    int p = lo + 1; // @44
                    while (p <= n + 1) { // @45
                        ++bit[p]; // @46
                        p += p & -p; // @47
                    }
                }
            }
        }
        return total; // @52
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
int b=in.range(in.num(),-2147483648,2147483647);
int c=in.range(in.num(),-2147483648,2147483647);
in.check(b<=c,"下界不能超过上界。");
return s.countRangeSum(a, b, c);
