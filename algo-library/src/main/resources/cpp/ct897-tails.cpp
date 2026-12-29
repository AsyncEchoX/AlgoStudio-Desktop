class Solution {
public:
    int minimumMountainRemovals(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> up(n); // @7
        vector<int> down(n); // @8
        for (int side = 0; side < 2; ++side) { // @9
            vector<int> tails(n); // @10
            int size = 0; // @11
            for (int p = 0; p < n; ++p) { // @12
                int i = side == 0 ? p : n - 1 - p; // @13
                int lo = 0; // @14
                int hi = size; // @15
                while (lo < hi) { // @16
                    int mid = (lo + hi) / 2; // @17
                    if (tails[mid] < nums[i]) { // @18
                        lo = mid + 1; // @19
                    } else { // @20
                        hi = mid; // @21
                    }
                }
                tails[lo] = nums[i]; // @24
                size = max(size, lo + 1); // @25
                if (side == 0) { // @26
                    up[i] = lo + 1; // @27
                } else { // @28
                    down[i] = lo + 1; // @29
                }
            }
        }
        int keep = 0; // @33
        for (int i = 1; i < n - 1; ++i) { // @34
            if (up[i] > 1 && down[i] > 1) { // @35
                int length = up[i] + down[i] - 1; // @36
                keep = max(keep, length); // @37
            }
        }
        return n - keep; // @40
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),3,48);
for(int z:a) in.range(z,1,1000000000);
bool ok=false; int low=a[0]; for(int i=1;i<int(a.size())-1;++i){if(low<a[i]) for(int j=i+1;j<int(a.size());++j) if(a[j]<a[i]) ok=true; low=min(low,a[i]);} in.check(ok,"必须能选出山形子序列。");
return s.minimumMountainRemovals(a);
