class Solution {
public:
    vector<int> findRightInterval(vector<vector<int>>& intervals) { // @5
        int n = int(intervals.size()); // @6
        vector<int> starts(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            starts[i] = i; // @9
        }
        stable_sort(starts.begin(), starts.end(), [&](int i, int j) { return intervals[i][0] < intervals[j][0]; }); // @11
        vector<int> out(n); // @12
        vector<int> ends(n); // @13
        for (int i = 0; i < n; ++i) { // @14
            ends[i] = i; // @15
        }
        stable_sort(ends.begin(), ends.end(), [&](int i, int j) { return intervals[i][1] < intervals[j][1]; }); // @17
        int p = 0; // @18
        for (int i : ends) { // @19
            int end = intervals[i][1]; // @20
            while (p < n && intervals[starts[p]][0] < end) { // @21
                p += 1; // @22
            }
            out[i] = p < n ? starts[p] : -1; // @24
        }
        return out; // @26
    }
};
%%
auto a=in.grid();
in.check(int(a.size()) >= 1 && int(a.size()) <= 32 && int(a[0].size()) == 2,"需要一到三十二个区间。");
set<int> seen;for(auto& p:a)in.check(p[0]<=p[1]&&seen.insert(p[0]).second,"起点重复或区间倒置。");
return s.findRightInterval(a);
