class Solution {
public:
    int maxDistance(const vector<vector<int>>& arrays) { // @5
        int n = int(arrays.size()); // @6
        int best = 0; // @7
        for (int i = 0; i < n - 1; ++i) { // @8
            const auto& row = arrays[i]; // @9
            int first = row.front(); // @10
            int last = row.back(); // @11
            for (int j = i + 1; j < n; ++j) { // @12
                const auto& other = arrays[j]; // @13
                int low = other.front(); // @14
                int high = other.back(); // @15
                int gap = max(last - low, high - first); // @16
                best = max(best, gap); // @17
            }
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
