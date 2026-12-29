class Solution {
public:
    vector<vector<int>> findMissingRanges(const vector<int>& a,int lo,int hi) { // @5
        vector<vector<int>> out; // @6
        int count = visit(a,0,a.size(),lo,hi,out); // @7
        return out; // @8
    }
    int visit(const vector<int>& a,int l,int r,int lo,int hi,vector<vector<int>>& out) { // @10
        if (lo>hi) { // @11
            return 0; // @12
        }
        if (l==r) { // @14
            out.push_back({lo,hi}); // @15
            return 1; // @16
        }
        int m = (l+r)/2; // @18
        int left = visit(a,l,m,lo,a[m]-1,out); // @19
        int right = visit(a,m+1,r,a[m]+1,hi,out); // @20
        return left+right; // @21
    }
};
%%
auto a=in.ints();
int lo=in.range(in.num(),-1000000000,1000000000);
int hi=in.range(in.num(),lo,1000000000);
in.check(a.size()<=40,"最多 40 项。");
int prev=lo-1;
for(int x:a){ in.check(prev<x && x<=hi,"数组须严格递增且在范围内。");
prev=x;
} return s.findMissingRanges(a,lo,hi);
