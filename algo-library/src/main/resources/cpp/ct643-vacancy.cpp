class Solution {
public:
    vector<vector<int>> reconstructQueue(vector<vector<int>>& people) { // @5
        int n = int(people.size()); // @6
        sort(people.begin(), people.end(), [](const auto& a, const auto& b){return (a[0] == b[0] ? b[1] - a[1] : a[0] - b[0]) < 0;}); // @7
        vector<vector<int>> out(n, vector<int>(2)); // @8
        vector<bool> free(n); // @9
        fill(free.begin(),free.end(),true); // @10
        for (const auto& p : people) { // @11
            int remain = p[1]; // @12
            for (int i = 0; i < n; ++i) { // @13
                if (free[i]) { // @14
                    if (remain == 0) { // @15
                        out[i] = p; // @16
                        free[i] = false; // @17
                        break; // @18
                    }
                    remain -= 1; // @20
                }
            }
        }
        return out; // @24
    }
};
%%
auto a=in.grid();
in.check(!a.empty() && a.size()<=16 && a[0].size()==2,"需要身高和人数。");
for(auto p:a){in.range(p[0],0,100);int k=0, same=0;for(auto q:a){if(q[0]>p[0] || (q[0]==p[0] && q[1]<p[1])) k++; if(p==q) same++;}in.check(same==1 && p[1]>=0 && p[1]<=k,"计数不合法。");}
return s.reconstructQueue(a);
