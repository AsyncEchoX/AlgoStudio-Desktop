class Solution {
public:
    int numBusesToDestination(vector<vector<int>>& routes, int source, int target) { // @5
        int n = int(routes.size()); // @6
        if (source == target) { // @7
            return 0; // @8
        }
        unordered_map<int, vector<int>> index; // @10
        for (int i = 0; i < n; ++i) { // @11
            for (int x : routes[i]) { // @12
                index[x].push_back(i); // @13
            }
        }
        vector<int> used(n); // @16
        unordered_map<int, int> dist; // @17
        dist[source] = 0; // @18
        deque<int> q; // @19
        q.push_back(source); // @20
        while (!q.empty()) { // @21
            int u = q.front(); q.pop_front(); // @22
            int count = dist[u]; // @23
            if (u == target) { // @24
                return count; // @25
            }
            for (int i : index[u]) { // @27
                if (used[i] == 0) { // @28
                    used[i] = 1; // @29
                    for (int v : routes[i]) { // @30
                        if (!dist.count(v)) { // @31
                            dist[v] = count + 1; // @32
                            q.push_back(v); // @33
                        }
                    }
                }
            }
        }
        return -1; // @39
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
