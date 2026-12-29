class Solution {
public:
    int maxCount(int m, int n, vector<vector<int>>& ops) { // @5
        int k = int(ops.size()); // @6
        int rows = m; // @7
        int cols = n; // @8
        for (auto& p : ops) { // @9
            rows = min(rows, p[0]); // @10
            cols = min(cols, p[1]); // @11
        }
        return rows * cols; // @13
    }
};
%%
int m=in.range(in.num(),1,40000);
int n=in.range(in.num(),1,40000);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=20 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,1,40000);

for(auto& p:a)in.check(p[0]<=m&&p[1]<=n,"操作越界。");
return s.maxCount(m,n,a);
