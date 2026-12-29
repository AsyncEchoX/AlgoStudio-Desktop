class Solution {
public:
    int minimumMountainRemovals(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> up(n); // @7
        vector<int> down(n); // @8
        for (int i = 0; i < n; ++i) { // @9
            up[i] = 1; // @10
            for (int j = 0; j < i; ++j) { // @11
                if (nums[j] < nums[i]) { // @12
                    up[i] = max(up[i], up[j] + 1); // @13
                }
            }
            int length = up[i]; // @16
        }
        for (int i = n - 1; i >= 0; --i) { // @18
            down[i] = 1; // @19
            for (int j = i + 1; j < n; ++j) { // @20
                if (nums[j] < nums[i]) { // @21
                    down[i] = max(down[i], down[j] + 1); // @22
                }
            }
            int length = down[i]; // @25
        }
        int keep = 0; // @27
        for (int i = 1; i < n - 1; ++i) { // @28
            if (up[i] > 1 && down[i] > 1) { // @29
                int length = up[i] + down[i] - 1; // @30
                keep = max(keep, length); // @31
            }
        }
        return n - keep; // @34
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),3,48);
for(int z:a) in.range(z,1,1000000000);
bool ok=false; int low=a[0]; for(int i=1;i<int(a.size())-1;++i){if(low<a[i]) for(int j=i+1;j<int(a.size());++j) if(a[j]<a[i]) ok=true; low=min(low,a[i]);} in.check(ok,"必须能选出山形子序列。");
return s.minimumMountainRemovals(a);
