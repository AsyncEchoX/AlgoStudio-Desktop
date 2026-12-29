class Solution {
public:
    int minKBitFlips(const vector<int>& nums, int k) { // @5
        int n = int(nums.size()); // @6
        vector<int> expire(n + 1); // @7
        int flip = 0; // @8
        int total = 0; // @9
        for (int i = 0; i < n; ++i) { // @10
            flip ^= expire[i]; // @11
            int value = nums[i] ^ flip; // @12
            if (value == 0) { // @13
                if (i + k > n) { // @14
                    return -1; // @15
                }
                flip ^= 1; // @17
                expire[i + k] = 1; // @18
                ++total; // @19
            }
        }
        return total; // @22
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,12);
for(int z:a) in.range(z,0,1);
int b=in.range(in.num(),1,12);
in.check(b<=int(a.size()),"窗口宽度不能超过数组长度。");
return s.minKBitFlips(a, b);
