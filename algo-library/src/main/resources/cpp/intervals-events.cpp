class Solution {
public:
    vector<vector<int>> merge(const vector<vector<int>>& data) { // @5
        int n = int(data.size()); // @6
        vector<int> starts(n); // @7
        vector<int> ends(n); // @8
        for (int k = 0; k < n; k++) { // @9
            starts[k] = data[k][0]; // @10
            ends[k] = data[k][1]; // @11
        }
        sort(starts.begin(),starts.end()); // @13
        sort(ends.begin(),ends.end()); // @14
        vector<vector<int>> ans; // @15
        int i = 0, j = 0, active = 0, begin = 0; // @16
        while (j < n) { // @17
            if (i < n && starts[i] <= ends[j]) { // @18
                if (active == 0) begin = starts[i]; // @19
                active++; // @20
                i++; // @21
            } else { // @22
                active--; // @23
                if (active == 0) { // @24
                    ans.push_back({begin,ends[j]}); // @25
                }
                j++; // @27
            }
        }
        return ans; // @30
    }
};
%%
auto a = in.grid();
for (const auto& x : a) in.check(x.size() == 2 && x[0] <= x[1], "每个区间必须给出起点和不小于起点的终点");
return s.merge(a);
