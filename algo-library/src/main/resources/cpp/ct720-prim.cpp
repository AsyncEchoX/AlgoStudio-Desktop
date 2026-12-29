class Solution {
public:
    int minimumCost(int n, vector<vector<int>>& connections) { // @5
        int cost = 0; // @6
        vector<int> inside(n + 1); // @7
        inside[1] = 1; // @8
        for (int i = 1; i < n; ++i) { // @9
            int price = 100001; // @10
            int city = -1; // @11
            for (const auto& e : connections) { // @12
                if (inside[e[0]] != inside[e[1]] && e[2] < price) { // @13
                    price = e[2]; // @14
                    city = inside[e[0]] == 0 ? e[0] : e[1]; // @15
                }
            }
            if (city < 0) { // @18
                return -1; // @19
            }
            inside[city] = 1; // @21
            cost += price; // @22
        }
        return cost; // @24
    }
};
%%
int n=in.range(in.num(),1,7);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=16 && (int(a.size())==0 || int(a[0].size())==3),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,100000);

for(auto e:a) in.check(e[0]>=1 && e[0]<=n && e[1]>=1 && e[1]<=n && e[0]!=e[1],"道路端点无效。");
return s.minimumCost(n,a);
