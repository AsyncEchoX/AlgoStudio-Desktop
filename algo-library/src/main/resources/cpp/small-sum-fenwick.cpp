class Solution {
public:
    long long smallSum(vector<int>& nums) { // @5
        vector<int> ordered = nums; // @6
        sort(ordered.begin(), ordered.end()); // @7
        int n = int(nums.size()); // @8
        vector<long long> tree = vector<long long>(n + 1); // @9
        long long total = 0LL; // @10
        for (int x : nums) { // @11
            int low = 0; // @12
            int high = n; // @13
            while (low < high) { // @14
                int mid = (low + high) / 2; // @15
                if (ordered[mid] < x) { // @16
                    low = mid + 1; // @17
                } else { // @18
                    high = mid; // @19
                }
            }
            int i = low; // @22
            while (i > 0) { // @23
                total += tree[i]; // @24
                i -= i & -i; // @25
            }
            i = low + 1; // @27
            while (i <= n) { // @28
                tree[i] += x; // @29
                i += i & -i; // @30
            }
        }
        return total; // @33
    }
};
%%
auto nums = in.ints();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 36, "nums 长度应在 0 到 36 之间。"s);
for (int item : nums) {
    in.check(-2000000000 <= item && item <= 2000000000, "nums 每个值应在 -2000000000 至 2000000000 之间。"s);
}
return s.smallSum(nums);
