class Solution {
public:
    int numWays(int n, vector<vector<int>>& relation, int k) { // @5
        int m = int(relation.size()); // @6
        vector<int> ways(n); // @7
        ways[0] = 1; // @8
        for (int t = 0; t < k; ++t) { // @9
            vector<int> nextCounts(n); // @10
            for (int e = 0; e < m; ++e) { // @11
                int a = relation[e][0]; // @12
                int b = relation[e][1]; // @13
                nextCounts[b] += ways[a]; // @14
            }
            ways.swap(nextCounts); // @16
        }
        return ways[n - 1]; // @18
    }
};
%%
int n=in.range(in.num(),2,10);
auto relation=in.grid();
in.check(int(relation.size())>=0 && int(relation.size())<=20 && (int(relation.size())==0 || int(relation[0].size())==2),"数据尺寸无效。");
for(auto& row:relation) for(int x:row) in.range(x,0,n-1);

int k=in.range(in.num(),1,5);
return s.numWays(n,relation,k);
