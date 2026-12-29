class Solution {
public:
    int findCheapestPrice(int n, vector<vector<int>>& flights, int src, int dst, int k) { // @5
        int limit = k + 1; // @6
        vector<int> cost(n); // @7
        fill(cost.begin(),cost.end(),10000); // @8
        cost[src] = 0; // @9
        for (int i = 0; i < limit; ++i) { // @10
            auto next = cost; // @11
            for (const auto& edge : flights) { // @12
                int price = cost[edge[0]] + edge[2]; // @13
                next[edge[1]] = min(next[edge[1]], price); // @14
            }
            cost = next; // @16
        }
        if (cost[dst] < 10000) { // @18
            return cost[dst]; // @19
        }
        return -1; // @21
    }
};
%%
int n=in.range(in.num(),2,6);
auto f=in.grid();
in.check(int(f.size())>=0 && int(f.size())<=12 && (int(f.size())==0 || int(f[0].size())==3),"数据尺寸无效。");
for(auto& row:f) for(int x:row) in.range(x,0,100);

int src=in.range(in.num(),0,5);
int t=in.range(in.num(),0,5);
int k=in.range(in.num(),0,5);
in.check(src < n && t < n && src != t && k < n,"端点或中转数无效。");
set<int> seen;
for(auto a:f) in.check(a[0]<n && a[1]<n && a[0]!=a[1] && a[2]>0 && seen.insert(a[0]*n+a[1]).second,"航班无效。");


return s.findCheapestPrice(n,f,src,t,k);
