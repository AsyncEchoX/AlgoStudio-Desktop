class Solution {
public:
    vector<int> topKFrequent(const vector<int>& nums, int k) { // @5
        unordered_map<int, int> freq; // @6 哈希表只负责计数，不保证迭代顺序
        vector<int> order; // 单独记下不同数字的首次出现顺序
        for (int i = 0; i < int(nums.size()); ++i) { // @7
            if (++freq[nums[i]] == 1) order.push_back(nums[i]); // @8 先更新频次，首次出现才入序列表
        }
        vector<vector<int>> buckets(nums.size() + 1); // @10,11 每种出现频次对应一个桶
        for (int key : order) { // @12 按首次出现顺序处理，确保同频时输出稳定
            int f = freq[key]; // @13
            buckets[f].push_back(key); // @14
        }
        vector<int> ans(k); // @16
        int used = 0; // @17
        for (int f = int(nums.size()); f > 0 && used < k; --f) { // @18
            for (int x : buckets[f]) { // @19
                ans[used++] = x; // @20
                if (used == k) break; // @21
            }
        }
        return ans; // @24
    }
};
%%
auto a = in.ints();
int types = int(unordered_set<int>(a.begin(), a.end()).size());
int k = in.range(in.num(), 0, types);
return s.topKFrequent(a, k);
