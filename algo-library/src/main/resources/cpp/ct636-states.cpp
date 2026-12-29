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
        vector<int> dist(size); // @15
        dist[0] = 1; // @16
        deque<int> q; // @17
        q.push_back(0); // @18
        while (!q.empty()) { // @19
            int id = q.front(); q.pop_front(); // @20
            int steps = dist[id] - 1; // @21
            int pos = id / 2; // @22
            if (pos == x) { // @23
                return steps; // @24
            }
            for (int d = 0; d < 2; ++d) { // @26
                if (d == 0 || id % 2 == 0) { // @27
                    int p = d == 0 ? pos + a : pos - b; // @28
                    if (p >= 0 && p <= limit && ban[p] == 0) { // @29
                        int to = 2 * p + d; // @30
                        if (dist[to] == 0) { // @31
                            dist[to] = steps + 2; // @32
                            q.push_back(to); // @33
                        }
                    }
                }
            }
        }
        return -1; // @39
    }
};
%%
auto f=in.ints();
int a=in.range(in.num(),1,10), b=in.range(in.num(),1,10), x=in.range(in.num(),0,20);
in.check(f.size()<=10 && set<int>(f.begin(),f.end()).size()==f.size(),"禁区列表无效。");
for(int i:f) in.check(i>=1 && i<=20 && i!=x,"禁区位置无效。");
return s.minimumJumps(f,a,b,x);
