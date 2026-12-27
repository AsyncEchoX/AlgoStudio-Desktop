class Solution {
public:
    int longestConsecutive(const vector<int>& a) { // @5
        unordered_set<long long> seen; // @6 用 unordered_set 判断数字是否存在，遍历次序另由 order 保存
        vector<long long> order; // 单独保留去重后首次出现的顺序，便于追踪每段的起点
        for (int v : a) { // @7
            if (seen.insert(v).second) order.push_back(v); // @8 插入时提升为 long long，只有 insert 返回的 second 为真才追加首次出现的值
        }
        int best = 0; // @10
        for (long long x : order) { // @11
            if (seen.contains(x - 1)) continue; // @12
            long long end = x; // @13
            while (seen.contains(end)) { // @14
                ++end; // @15
            }
            best = max(best, int(end - x)); // @17
        }
        return best; // @19
    }
};
%%
return s.longestConsecutive(in.ints());
