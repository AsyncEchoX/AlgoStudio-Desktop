class Solution {
public:
    vector<int> ancestors(const vector<int>& parent,const vector<vector<int>>& queries) { // @5
        vector<int> out(queries.size()); // @6
        int n = int(parent.size()); // @7
        int levels = 1; // @8
        while ((1LL<<levels)<=n) { // @9
            levels++; // @10
        }
        vector<vector<int>> up(levels,vector<int>(n)); // @12
        up[0]=parent; // @13
        for (int b=1;b<levels;b++) { // @14
            for (int v=0;v<n;v++) { // @15
                int mid = up[b-1][v]; // @16
                up[b][v] = mid<0 ? -1 : up[b-1][mid]; // @17
            }
        }
        for (int i=0;i<int(queries.size());i++) { // @20
            int u = queries[i][0]; // @21
            int k = queries[i][1]; // @22
            int b = 0; // @23
            while (k>0 && u>=0) { // @24
                if ((k&1)!=0) { // @25
                    u = up[b][u]; // @26
                }
                k >>= 1; // @28
                b++; // @29
            }
            out[i] = u; // @31
        }
        return out; // @33
    }
};
%%
auto a=in.ints();
int n=int(a.size());
in.check(n>=1 && n<=40 && a[0]==-1,"根的父编号应为 -1，长度 1 至 40。");
for(int i=1;i<n;i++) in.range(a[i],0,n-1);
for(int i=1;i<n;i++){ int u=i;
for(int t=0;t<n && u!=-1;t++) u=a[u];
in.check(u==-1,"父指针存在环。");
} auto q=in.grid();
in.check(q.size()>=1 && q.size()<=20,"需要 1 至 20 组查询。");
for(const auto& p:q) in.check(p.size()==2 && p[0]>=0 && p[0]<n && p[1]>=1 && p[1]<=n,"需要有效节点与步数。");
return s.ancestors(a,q);
