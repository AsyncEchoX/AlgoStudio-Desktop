class Solution {
public:
    int findNumberOfLIS(vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> sortedValues = nums; // @7
        sort(sortedValues.begin(), sortedValues.end()); // @8
        vector<int> lengths = vector<int>(n + 1); // @9
        vector<int> counts = vector<int>(n + 1); // @10
        int best = 0; // @11
        int ans = 0; // @12
        for (int x : nums) { // @13
            int low = 0; // @14
            int high = n; // @15
            while (low < high) { // @16
                int mid = (low + high) / 2; // @17
                if (sortedValues[mid] < x) { // @18
                    low = mid + 1; // @19
                } else { // @20
                    high = mid; // @21
                }
            }
            int p = low; // @24
            int length = 0; // @25
            int ways = 0; // @26
            while (p > 0) { // @27
                if (lengths[p] > length) { // @28
                    length = lengths[p]; // @29
                    ways = counts[p]; // @30
                } else { // @31
                    if (lengths[p] == length) { // @32
                        ways += counts[p]; // @33
                    }
                }
                p -= p & -p; // @36
            }
            if (length == 0) { // @38
                ways = 1; // @39
            }
            length += 1; // @41
            p = low + 1; // @42
            while (p <= n) { // @43
                if (lengths[p] < length) { // @44
                    lengths[p] = length; // @45
                    counts[p] = ways; // @46
                } else { // @47
                    if (lengths[p] == length) { // @48
                        counts[p] += ways; // @49
                    }
                }
                p += p & -p; // @52
            }
            if (length > best) { // @54
                best = length; // @55
                ans = ways; // @56
            } else { // @57
                if (length == best) { // @58
                    ans += ways; // @59
                }
            }
        }
        return ans; // @63
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 32, "nums 长度应在 0 到 32 之间。"s);
for (int item : nums) {
    in.check(-1000000 <= item && item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。"s);
}
return s.findNumberOfLIS(nums);
