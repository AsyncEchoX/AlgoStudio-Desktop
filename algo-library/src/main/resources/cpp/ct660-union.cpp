class Solution {
public:
    vector<int> numIslands2(int m, int n, vector<vector<int>>& positions) { // @5
        int turns = int(positions.size()); // @6
        vector<int> out(turns); // @7
        vector<int> delta = {-1, 0, 1, 0, -1}; // @8
        vector<int> parent(m * n); // @9
        fill(parent.begin(), parent.end(), -1); // @10
        vector<int> size(m * n); // @11
        int count = 0; // @12
        for (int t = 0; t < turns; ++t) { // @13
            int r = positions[t][0]; // @14
            int c = positions[t][1]; // @15
            int id = r * n + c; // @16
            if (parent[id] < 0) { // @17
                parent[id] = id; // @18
                size[id] = 1; // @19
                count += 1; // @20
                for (int d = 0; d < 4; ++d) { // @21
                    int u = r + delta[d]; // @22
                    int v = c + delta[d + 1]; // @23
                    if (u >= 0 && u < m && v >= 0 && v < n) { // @24
                        int other = u * n + v; // @25
                        if (parent[other] >= 0) { // @26
                            int a = id; // @27
                            while (parent[a] != a) { // @28
                                parent[a] = parent[parent[a]]; // @29
                                a = parent[a]; // @30
                            }
                            int b = other; // @32
                            while (parent[b] != b) { // @33
                                parent[b] = parent[parent[b]]; // @34
                                b = parent[b]; // @35
                            }
                            if (a != b) { // @37
                                if (size[a] < size[b]) { // @38
                                    int tmp = a; // @39
                                    a = b; // @40
                                    b = tmp; // @41
                                }
                                parent[b] = a; // @43
                                size[a] += size[b]; // @44
                                count -= 1; // @45
                            }
                        }
                    }
                }
            }
            out[t] = count; // @51
        }
        return out; // @53
    }
};
%%
int m=in.range(in.num(),1,5), n=in.range(in.num(),1,5);
auto a=in.grid();
in.check(!a.empty() && a.size()<=12 && a[0].size()==2,"需要坐标对。");
for(auto p:a){in.range(p[0],0,m-1);in.range(p[1],0,n-1);}
return s.numIslands2(m,n,a);
