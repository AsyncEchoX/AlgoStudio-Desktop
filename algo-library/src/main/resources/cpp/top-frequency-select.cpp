class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) { // @5
        unordered_map<int, int> freq = unordered_map<int, int>(); // @6
        vector<int> order = vector<int>(); // @7
        for (int num : nums) { // @8
            if (!freq.contains(num)) { // @9
                order.push_back(num); // @10
            }
            freq[num] = (freq.contains(num) ? freq.at(num) : 0) + 1; // @12
        }
        vector<int> ans = vector<int>(); // @14
        for (int step = 0; step < k; ++step) { // @15
            int winner = order[0]; // @16
            for (int num : order) { // @17
                if (freq[num] > freq[winner]) { // @18
                    winner = num; // @19
                }
            }
            ans.push_back(winner); // @22
            freq[winner] = 0; // @23
        }
        return ans; // @25
    }
};
%%
auto nums = in.ints();
auto k = in.num();
unordered_set<int> seen = unordered_set<int>();
for (int value : nums) {
    seen.insert(value);
}
in.check(0 <= k && k <= int(seen.size()), "k 超过不同值个数。"s);
return s.topKFrequent(nums, k);
