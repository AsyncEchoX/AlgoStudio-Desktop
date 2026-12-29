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
        for (int i = 0; i < n; ++i) { // @13
            int end = intervals[i][1]; // @14
            int lo = 0; // @15
            int hi = n; // @16
            while (lo < hi) { // @17
                int mid = (lo + hi) / 2; // @18
                if (intervals[starts[mid]][0] < end) { // @19
                    lo = mid + 1; // @20
                }
                else { // @22
                    hi = mid; // @23
                }
            }
            out[i] = lo < n ? starts[lo] : -1; // @26
        }
        return out; // @28
    }
};
%%
auto a=in.grid();
in.check(int(a.size()) >= 1 && int(a.size()) <= 32 && int(a[0].size()) == 2,"需要一到三十二个区间。");
set<int> seen;for(auto& p:a)in.check(p[0]<=p[1]&&seen.insert(p[0]).second,"起点重复或区间倒置。");
return s.findRightInterval(a);
