class Solution {
public:
    vector<vector<int>> employeeFreeTime(vector<vector<int>>& work) { // @5
        int n = int(work.size()); // @6
        vector<vector<int>> out; // @7
        stable_sort(work.begin(),work.end(),[](const auto& a, const auto& b){return a[1]<b[1];}); // @8
        int right = work[0][2]; // @9
        for (const auto& block : work) { // @10
            if (block[1] > right) { // @11
                out.push_back({right, block[1]}); // @12
            }
            right = max(right, block[2]); // @14
        }
        return out; // @16
    }
};
%%
auto a=in.grid(); vector<int> ends(9);
in.check(!a.empty() && a.size()<=16 && a[0].size()==3,"工作记录无效。");
for(auto r:a){int i=in.range(r[0],1,8); in.range(r[1],ends[i],39); ends[i]=in.range(r[2],r[1]+1,40);}
return s.employeeFreeTime(a);
