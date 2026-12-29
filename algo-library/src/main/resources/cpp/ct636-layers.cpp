class Solution {
public:
    int minimumJumps(vector<int>& forbidden, int a, int b, int x) { // @5
        int limit = x + a + b; // @6
        for (int p : forbidden) { // @7
            limit = max(limit, p + a + b); // @8
        }
        vector<int> ban(limit + 1); // @10
        for (int p : forbidden) { // @11
            ban[p] = 1; // @12
        }
        int size = 2 * (limit + 1); // @14
        vector<int> curr(size); // @15
        curr[0] = 1; // @16
        for (int steps = 0; steps < size; ++steps) { // @17
            vector<int> next(size); // @18
            for (int id = 0; id < size; ++id) { // @19
                if (curr[id] == 1) { // @20
                    int pos = id / 2; // @21
                    if (pos == x) { // @22
                        return steps; // @23
                    }
                    for (int d = 0; d < 2; ++d) { // @25
                        if (d == 0 || id % 2 == 0) { // @26
                            int p = d == 0 ? pos + a : pos - b; // @27
                            if (p >= 0 && p <= limit && ban[p] == 0) { // @28
                                int to = 2 * p + d; // @29
                                next[to] = 1; // @30
                            }
                        }
                    }
                }
            }
            curr = next; // @36
        }
        return -1; // @38
    }
};
%%
auto f=in.ints();
int a=in.range(in.num(),1,10), b=in.range(in.num(),1,10), x=in.range(in.num(),0,20);
in.check(f.size()<=10 && set<int>(f.begin(),f.end()).size()==f.size(),"禁区列表无效。");
for(int i:f) in.check(i>=1 && i<=20 && i!=x,"禁区位置无效。");
return s.minimumJumps(f,a,b,x);
