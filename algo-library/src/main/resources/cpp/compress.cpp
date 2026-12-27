class Solution {
public:
    vector<int> arrayRankTransform(const vector<int>& a) { // @5
        auto sorted = a; // @6
        sort(sorted.begin(), sorted.end()); // @7
        unordered_map<int, int> rank; // @8 哈希表保存每个不同值第一次获得的名次
        for (int x : sorted) { // @9
            rank.try_emplace(x, int(rank.size()) + 1); // @10 已出现过的键保留原名次
        }
        vector<int> ans(a.size()); // @12
        for (int i = 0; i < int(a.size()); ++i) { // @13
            ans[i] = rank.at(a[i]); // @14
        }
        return ans; // @16
    }
};
%%
return s.arrayRankTransform(in.ints());
