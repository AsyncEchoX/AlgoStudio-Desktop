class Solution {
public:
    vector<int> maxSumOfThreeSubarrays(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        int m = n - k + 1; // @7
        vector<int> sum(m); // @8
        int value = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            value += nums[i]; // @11
            if (i >= k) { // @12
                value -= nums[i - k]; // @13
            }
            if (i >= k - 1) { // @15
                sum[i - k + 1] = value; // @16
            }
        }
        vector<int> left(m); // @19
        vector<int> right(m); // @20
        for (int i = 1; i < m; ++i) { // @21
            left[i] = left[i - 1]; // @22
            if (sum[i] > sum[left[i]]) { // @23
                left[i] = i; // @24
            }
        }
        right[m - 1] = m - 1; // @27
        for (int i = m - 2; i >= 0; --i) { // @28
            right[i] = right[i + 1]; // @29
            if (sum[i] >= sum[right[i]]) { // @30
                right[i] = i; // @31
            }
        }
        vector<int> ans(3); // @34
        int best = -1; // @35
        for (int j = k; j < m - k; ++j) { // @36
            int a = left[j - k]; // @37
            int b = right[j + k]; // @38
            int score = sum[a] + sum[j] + sum[b]; // @39
            if (score > best) { // @40
                best = score; // @41
                ans[0] = a; // @42
                ans[1] = j; // @43
                ans[2] = b; // @44
            }
        }
        return ans; // @47
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),3,100);
for(int z:a) in.range(z,1,65535);
int b=in.range(in.num(),1,33);
in.check(3*b<=a.size(),"需要容纳三个窗口。");
return s.maxSumOfThreeSubarrays(a, b);
