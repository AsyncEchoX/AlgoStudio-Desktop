class Solution {
public:
    long long minMoves2(const vector<int>& nums) { // @5
        int n = int(nums.size()); // @6
        vector<int> a = nums; // @7
        sort(a.begin(), a.end()); // @8
        int left = 0; // @9
        int right = n - 1; // @10
        long long total = 0; // @11
        while (left < right) { // @12
            long long gap = static_cast<long long>(a[right]) - a[left]; // @13
            total += gap; // @14
            ++left; // @15
            --right; // @16
        }
        return total; // @18
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,48);
return s.minMoves2(a);
