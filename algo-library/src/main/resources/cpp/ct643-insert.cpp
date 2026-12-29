class Solution {
public:
    vector<vector<int>> reconstructQueue(vector<vector<int>>& people) { // @5
        int n = int(people.size()); // @6
        sort(people.begin(), people.end(), [](const auto& a, const auto& b){return (a[0] == b[0] ? a[1] - b[1] : b[0] - a[0]) < 0;}); // @7
        vector<vector<int>> out; // @8
        for (const auto& p : people) { // @9
            out.insert(out.begin()+p[1],p); // @10
        }
        return out; // @12
    }
};
%%
auto a=in.grid();
in.check(!a.empty() && a.size()<=16 && a[0].size()==2,"需要身高和人数。");
for(auto p:a){in.range(p[0],0,100);int k=0, same=0;for(auto q:a){if(q[0]>p[0] || (q[0]==p[0] && q[1]<p[1])) k++; if(p==q) same++;}in.check(same==1 && p[1]>=0 && p[1]<=k,"计数不合法。");}
return s.reconstructQueue(a);
