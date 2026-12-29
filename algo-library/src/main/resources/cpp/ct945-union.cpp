class Solution {
public:
    int makeConnected(int n, vector<vector<int>>& connections) { // @5
        int m = int(connections.size()); // @6
        if (m < n - 1) { // @7
            return -1; // @8
        }
        vector<int> parent(n); // @10
        vector<int> size(n); // @11
        int groups = n; // @12
        for (int i = 0; i < n; ++i) { // @13
            parent[i] = i; // @14
            size[i] = 1; // @15
        }
        for (auto& p : connections) { // @17
            int a = p[0]; // @18
            while (parent[a] != a) { // @19
                a = parent[a]; // @20
            }
            int b = p[1]; // @22
            while (parent[b] != b) { // @23
                b = parent[b]; // @24
            }
            if (a != b) { // @26
                if (size[a] > size[b]) { // @27
                    int tmp = a; // @28
                    a = b; // @29
                    b = tmp; // @30
                }
                parent[a] = b; // @32
                size[b] += size[a]; // @33
                groups -= 1; // @34
            }
        }
        return groups - 1; // @37
    }
};
%%
int n=in.range(in.num(),1,12);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=32 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,n-1);

set<int> seen;
for(auto& p:a){int x=min(p[0],p[1]),y=max(p[0],p[1]);in.check(x<y&&seen.insert(x*n+y).second,"不能有自环或重复连接。");}



return s.makeConnected(n,a);
