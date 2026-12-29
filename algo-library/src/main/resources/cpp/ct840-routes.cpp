class Solution {
public:
    int numBusesToDestination(vector<vector<int>>& routes, int source, int target) { // @5
        int n = int(routes.size()); // @6
        if (source == target) { // @7
            return 0; // @8
        }
        vector<vector<int>> link(n, vector<int>(n)); // @10
        for (int i = 0; i < n; ++i) { // @11
            for (int j = i + 1; j < n; ++j) { // @12
                for (int a : routes[i]) { // @13
                    for (int b : routes[j]) { // @14
                        if (a == b) { // @15
                            link[i][j] = 1; // @16
                            link[j][i] = 1; // @17
                        }
                    }
                }
            }
        }
        vector<int> dist(n); // @23
        deque<int> q; // @24
        for (int i = 0; i < n; ++i) { // @25
            for (int x : routes[i]) { // @26
                if (x == source && dist[i] == 0) { // @27
                    dist[i] = 1; // @28
                    q.push_back(i); // @29
                }
            }
        }
        while (!q.empty()) { // @33
            int u = q.front(); q.pop_front(); // @34
            for (int x : routes[u]) { // @35
                if (x == target) { // @36
                    return dist[u]; // @37
                }
            }
            for (int v = 0; v < n; ++v) { // @40
                if (link[u][v] == 1 && dist[v] == 0) { // @41
                    dist[v] = dist[u] + 1; // @42
                    q.push_back(v); // @43
                }
            }
        }
        return -1; // @47
    }
};
%%
auto l=in.ints(),a=in.ints();
in.check(int(l.size()) <= 8,"线路过多。");
int sum=0;for(int x:l)sum+=in.range(x,1,7);
in.check(int(a.size())==sum,"站号数量不匹配。");
for(int x:a)in.range(x,0,2147483647);
vector<vector<int>> routes(l.size());int p=0;
for(int i=0;i<int(l.size());i++){routes[i].assign(a.begin()+p,a.begin()+p+l[i]);p+=l[i];}


int s0=in.range(in.num(),0,2147483647),t=in.range(in.num(),0,2147483647);
return s.numBusesToDestination(routes,s0,t);
