class Solution {
public:
    vector<int> minAvailableDuration(vector<vector<int>>& a, vector<vector<int>>& b, int duration) { // @5
        int m = int(a.size()); // @6
        int n = int(b.size()); // @7
        int best = -1; // @8
        for (int i = 0; i < m; ++i) { // @9
            for (int j = 0; j < n; ++j) { // @10
                int lo = max(a[i][0], b[j][0]); // @11
                int hi = min(a[i][1], b[j][1]); // @12
                if (hi - lo >= duration) { // @13
                    if (best < 0 || lo < best) { // @14
                        best = lo; // @15
                    }
                }
            }
        }
        if (best >= 0) { // @20
            return {best, best + duration}; // @21
        }
        return {}; // @23
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=12 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,2147483647);

auto b=in.grid();
in.check(int(b.size())>=0 && int(b.size())<=12 && (int(b.size())==0 || int(b[0].size())==2),"数据尺寸无效。");
for(auto& row:b) for(int x:row) in.range(x,0,2147483647);

int t=in.range(in.num(),1,2147483647);
for(int i=0;i<int(a.size());i++){in.check(a[i][0]<a[i][1],"区间长度必须为正。");for(int j=0;j<i;j++)in.check(a[i][0]>=a[j][1]||a[j][0]>=a[i][1],"同一人的区间不能重叠。");}

for(int i=0;i<int(b.size());i++){in.check(b[i][0]<b[i][1],"区间长度必须为正。");for(int j=0;j<i;j++)in.check(b[i][0]>=b[j][1]||b[j][0]>=b[i][1],"同一人的区间不能重叠。");}

return s.minAvailableDuration(a,b,t);
