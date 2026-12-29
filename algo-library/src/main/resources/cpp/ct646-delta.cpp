class Solution {
public:
    vector<vector<int>> employeeFreeTime(vector<vector<int>>& work) { // @5
        int n = int(work.size()); // @6
        vector<vector<int>> out; // @7
        vector<int> delta(41); // @8
        int left = 40; // @9
        int right = 0; // @10
        for (const auto& block : work) { // @11
            delta[block[1]] += 1; // @12
            delta[block[2]] -= 1; // @13
            left = min(left, block[1]); // @14
            right = max(right, block[2]); // @15
        }
        int active = 0; // @17
        int gap = -1; // @18
        for (int t = left; t < right; ++t) { // @19
            active += delta[t]; // @20
            if (active == 0 && gap < 0) { // @21
                gap = t; // @22
            }
            if (active > 0 && gap >= 0) { // @24
                out.push_back({gap,t}); // @25
                gap = -1; // @26
            }
        }
        return out; // @29
    }
};
%%
auto a=in.grid(); vector<int> ends(9);
in.check(!a.empty() && a.size()<=16 && a[0].size()==3,"工作记录无效。");
for(auto r:a){int i=in.range(r[0],1,8); in.range(r[1],ends[i],39); ends[i]=in.range(r[2],r[1]+1,40);}
return s.employeeFreeTime(a);
