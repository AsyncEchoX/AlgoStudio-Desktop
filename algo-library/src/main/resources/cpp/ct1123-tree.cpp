class Solution {
public:
    int reversePairs(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> a = nums; // @7
        sort(a.begin(), a.end()); // @8
        vector<int> tree(n + 1); // @9
        int total = 0; // @10
        for (int i = n - 1; i >= 0; --i) { // @11
            int lo = 0; // @12
            int hi = n; // @13
            while (lo < hi) { // @14
                int mid = (lo + hi) / 2; // @15
                if (2LL * a[mid] < nums[i]) { // @16
                    lo = mid + 1; // @17
                } else { // @18
                    hi = mid; // @19
                }
            }
            int x = lo; // @22
            while (x > 0) { // @23
                total += tree[x]; // @24
                x -= x & -x; // @25
            }
            lo = 0; // @27
            hi = n; // @28
            while (lo < hi) { // @29
                int mid = (lo + hi) / 2; // @30
                if (a[mid] < nums[i]) { // @31
                    lo = mid + 1; // @32
                } else { // @33
                    hi = mid; // @34
                }
            }
            x = lo + 1; // @37
            while (x <= n) { // @38
                ++tree[x]; // @39
                x += x & -x; // @40
            }
        }
        return total; // @43
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
return s.reversePairs(a);
