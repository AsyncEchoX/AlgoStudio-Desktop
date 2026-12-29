class Solution {
public:
    int minimumCost(int n, vector<vector<int>>& connections) { // @5
        int cost = 0; // @6
        vector<int> parent(n + 1); // @7
        vector<int> size(n + 1); // @8
        for (int i = 1; i < n + 1; ++i) { // @9
            parent[i] = i; // @10
            size[i] = 1; // @11
        }
        int parts = n; // @13
        stable_sort(connections.begin(),connections.end(),[](const auto& a,const auto& b){return a[2]<b[2];}); // @14
        for (const auto& e : connections) { // @15
            int a = e[0]; // @16
            while (parent[a] != a) { // @17
                parent[a] = parent[parent[a]]; // @18
                a = parent[a]; // @19
            }
            int b = e[1]; // @21
            while (parent[b] != b) { // @22
                parent[b] = parent[parent[b]]; // @23
                b = parent[b]; // @24
            }
            if (a != b) { // @26
                if (size[a] < size[b]) { // @27
                    int temp = a; // @28
                    a = b; // @29
                    b = temp; // @30
                }
                parent[b] = a; // @32
                size[a] += size[b]; // @33
                cost += e[2]; // @34
                parts -= 1; // @35
            }
        }
        if (parts > 1) { // @38
            return -1; // @39
        }
        return cost; // @41
    }
};
%%
int n=in.range(in.num(),1,7);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=16 && (int(a.size())==0 || int(a[0].size())==3),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,100000);

for(auto e:a) in.check(e[0]>=1 && e[0]<=n && e[1]>=1 && e[1]<=n && e[0]!=e[1],"道路端点无效。");
return s.minimumCost(n,a);
