class Solution {
public:
    vector<vector<int>> findMissingRanges(const vector<int>& a,int lo,int hi) { // @5
        vector<vector<int>> out; // @6
        int start = lo; // @7
        for (int x:a) { // @8
            if (start<x) { // @9
                out.push_back({start,x-1}); // @10
            }
            start = x+1; // @12
        }
        if (start<=hi) { // @14
            out.push_back({start,hi}); // @15
        }
        return out; // @17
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
