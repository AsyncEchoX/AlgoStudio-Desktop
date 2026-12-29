class Solution {
public:
    int minSwap(const vector<int>& nums1, const vector<int>& nums2) { // @5
        int n = int(nums1.size()); // @6
        int keep = 0; // @7
        int swap = 1; // @8
        int inf = n + 1; // @9
        for (int i = 1; i < n; ++i) { // @10
            bool same = nums1[i] > nums1[i - 1] && nums2[i] > nums2[i - 1]; // @11
            bool cross = nums1[i] > nums2[i - 1] && nums2[i] > nums1[i - 1]; // @12
            int a = inf; // @13
            int b = inf; // @14
            if (same) { // @15
                a = keep; // @16
                b = min(b, swap + 1); // @17
            }
            if (cross) { // @19
                a = min(a, swap); // @20
                b = min(b, keep + 1); // @21
            }
            keep = a; // @23
            swap = b; // @24
        }
        int ans = min(keep, swap); // @26
        if (ans == inf) { // @27
            return -1; // @28
        }
        return ans; // @30
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,0,200000);
auto b=in.ints(); in.range(int(b.size()),1,100);
for(int z:b) in.range(z,0,200000);
in.check(a.size()==b.size(),"要求等长数组。");
return s.minSwap(a, b);
