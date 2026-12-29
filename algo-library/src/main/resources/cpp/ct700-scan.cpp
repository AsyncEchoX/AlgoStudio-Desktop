class Solution {
public:
    int countRangeSum(const vector<int>& nums, int lower, int upper) { // @5
        int n = int(nums.size()); // @6
        int total = 0; // @7
        for (int l = 0; l < n; ++l) { // @8
            long long sum = 0; // @9
            for (int r = l; r < n; ++r) { // @10
                sum += nums[r]; // @11
                if (lower <= sum && sum <= upper) { // @12
                    ++total; // @13
                }
            }
        }
        return total; // @17
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
int b=in.range(in.num(),-2147483648,2147483647);
int c=in.range(in.num(),-2147483648,2147483647);
in.check(b<=c,"下界不能超过上界。");
return s.countRangeSum(a, b, c);
