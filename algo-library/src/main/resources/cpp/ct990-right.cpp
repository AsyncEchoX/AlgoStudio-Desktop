class Solution {
public:
    int intersectionSizeTwo(const vector<vector<int>>& intervals) { // @5
        int n = int(intervals.size()); // @6
        vector<vector<int>> a = intervals; // @7
        sort(a.begin(), a.end(), [](const auto& x, const auto& y) { return x[1] != y[1] ? x[1] < y[1] : x[0] > y[0]; }); // @8
        int low = -2; // @9
        int high = -1; // @10
        int total = 0; // @11
        for (int i = 0; i < n; ++i) { // @12
            int left = a[i][0]; // @13
            int right = a[i][1]; // @14
            if (left > high) { // @15
                low = right - 1; // @16
                high = right; // @17
                total += 2; // @18
            } else { // @19
                if (left > low) { // @20
                    low = high; // @21
                    high = right; // @22
                    ++total; // @23
                }
            }
        }
        return total; // @27
    }
};
%%
auto a=in.grid();
in.range(int(a.size()),1,24);
in.range(int(a[0].size()),2,2);
for(const auto& row:a) for(int v:row) in.range(v,0,80);
for(auto& row:a) in.check(row[0]<row[1],"左端点应小于右端点。"); return s.intersectionSizeTwo(a);
