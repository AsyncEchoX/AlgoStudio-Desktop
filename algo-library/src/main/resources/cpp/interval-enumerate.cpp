class Solution {
public:
    vector<vector<int>> intervalIntersection(vector<vector<int>>& a, vector<vector<int>>& b) { // @5
        vector<vector<int>> result = vector<vector<int>>(); // @6
        for (const auto& first : a) { // @7
            for (const auto& second : b) { // @8
                if (second[1] < first[0]) { // @9
                    continue; // @10
                }
                if (second[0] > first[1]) { // @12
                    break; // @13
                }
                int left = std::max(first[0], second[0]); // @15
                int right = std::min(first[1], second[1]); // @16
                result.push_back(vector<int>{left, right}); // @17
            }
        }
        return result; // @20
    }
};
%%
auto a = in.grid();
auto b = in.grid();
in.check(int(a.size()) <= 20, "每组最多 20 个区间。"s);
for (int jIn = 0; jIn < int(a.size()); ++jIn) {
    in.check(int(a[jIn].size()) == 2 && a[jIn][0] <= a[jIn][1], "需要闭区间的左右端点。"s);
    if (jIn > 0) {
        in.check(a[jIn - 1][1] < a[jIn][0], "同组区间应升序且互不相交。"s);
    }
}
in.check(int(b.size()) <= 20, "每组最多 20 个区间。"s);
for (int jIn = 0; jIn < int(b.size()); ++jIn) {
    in.check(int(b[jIn].size()) == 2 && b[jIn][0] <= b[jIn][1], "需要闭区间的左右端点。"s);
    if (jIn > 0) {
        in.check(b[jIn - 1][1] < b[jIn][0], "同组区间应升序且互不相交。"s);
    }
}
return s.intervalIntersection(a, b);
