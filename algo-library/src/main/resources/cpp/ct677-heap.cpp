class Solution {
public:
    int findCheapestPrice(int n, vector<vector<int>>& flights, int src, int dst, int k) { // @5
        int limit = k + 1; // @6
        vector<vector<int>> done(limit + 1, vector<int>(n)); // @7
        priority_queue<array<int,3>,vector<array<int,3>>,greater<>> heap; // @8
        heap.push({0,0,src}); // @9
        while (!heap.empty()) { // @10
            auto top = heap.top(); heap.pop(); // @11
            int used = top[1]; // @12
            int u = top[2]; // @13
            if (u == dst) { // @14
                return top[0]; // @15
            }
            if (used < limit && done[used][u] == 0) { // @17
                done[used][u] = 1; // @18
                for (const auto& edge : flights) { // @19
                    if (edge[0] == u) { // @20
                        heap.push({top[0]+edge[2],used+1,edge[1]}); // @21
                    }
                }
            }
        }
        return -1; // @26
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
