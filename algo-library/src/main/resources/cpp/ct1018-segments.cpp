class Solution {
public:
    int minSwap(const vector<int>& nums1, const vector<int>& nums2) { // @5
        int n = int(nums1.size()); // @6
        int length = 1; // @7
        int bit = 0; // @8
        int ones = 0; // @9
        int total = 0; // @10
        for (int i = 1; i < n; ++i) { // @11
            bool same = nums1[i] > nums1[i - 1] && nums2[i] > nums2[i - 1]; // @12
            bool cross = nums1[i] > nums2[i - 1] && nums2[i] > nums1[i - 1]; // @13
            if (same == false && cross == false) { // @14
                return -1; // @15
            }
            if (same && cross) { // @17
                total += min(ones, length - ones); // @18
                bit = 0; // @19
                ones = 0; // @20
                length = 1; // @21
            } else { // @22
                if (cross) { // @23
                    bit = 1 - bit; // @24
                }
                ones += bit; // @26
                ++length; // @27
            }
        }
        total += min(ones, length - ones); // @30
        return total; // @31
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,100);
for(int z:a) in.range(z,0,200000);
auto b=in.ints(); in.range(int(b.size()),1,100);
for(int z:b) in.range(z,0,200000);
in.check(a.size()==b.size(),"要求等长数组。");
return s.minSwap(a, b);
