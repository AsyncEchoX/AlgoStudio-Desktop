class Solution {
public:
    vector<int> smallestK(vector<int>& nums, int k) { // @5
        if (k == 0) { // @6
            return vector<int>(0); // @7
        }
        priority_queue<int> heap = priority_queue<int>(); // @9
        for (int x : nums) { // @10
            if (int(heap.size()) < k) { // @11
                heap.push(x); // @12
            } else { // @13
                if (x < heap.top()) { // @14
                    heap.pop(); // @15
                    heap.push(x); // @16
                }
            }
        }
        vector<int> ans = vector<int>(k); // @20
        for (int i = k - 1; i > -1; --i) { // @21
            ans[i] = heap.top(); // @22
            heap.pop(); // @23
        }
        return ans; // @25
    }
};
%%
auto nums = in.ints();
auto k = in.num();
in.check(0 <= int(nums.size()) && int(nums.size()) <= 48, "nums 长度应在 0 到 48 之间。"s);
for (int item : nums) {
    in.check(-10000 <= item && item <= 10000, "nums 每个值应在 -10000 至 10000 之间。"s);
}
in.check(0 <= k && k <= int(nums.size()), "k 应在 0 与数组长度之间。"s);
return s.smallestK(nums, k);
