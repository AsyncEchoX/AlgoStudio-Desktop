class Solution {
public:
    int maxDistance(const vector<vector<int>>& arrays) { // @5
        int n = int(arrays.size()); // @6
        int best = 0; // @7
        const auto& initial = arrays[0]; // @8
        int lo = initial.front(); // @9
        int hi = initial.back(); // @10
        for (int i = 1; i < n; ++i) { // @11
            const auto& row = arrays[i]; // @12
            int first = row.front(); // @13
            int last = row.back(); // @14
            int gap = max(last - lo, hi - first); // @15
            best = max(best, gap); // @16
            lo = min(lo, first); // @17
            hi = max(hi, last); // @18
        }
        return best; // @20
    }
};
%%
int n=in.range(in.num(),2,32);
vector<vector<int>> rows;
for(int i=0;i<n;++i){
    auto a=in.ints();
    in.range(int(a.size()),1,32);
    for(int v:a) in.range(v,-10000,10000);
    in.check(is_sorted(a.begin(),a.end()),"每个数组应非递减。");
    rows.push_back(a);
}
return s.maxDistance(rows);
