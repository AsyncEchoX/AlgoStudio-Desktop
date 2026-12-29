class Solution {
public:
    int numWays(int n, vector<vector<int>>& relation, int k) { // @5
        int m = int(relation.size()); // @6
        vector<vector<int>> adj; // @7
        for (int i = 0; i < n; ++i) { // @8
            adj.emplace_back(); // @9
        }
        for (auto& p : relation) { // @11
            adj[p[0]].push_back(p[1]); // @12
        }
        int states = (k + 1) * n; // @14
        vector<int> ways(states); // @15
        vector<int> done(states); // @16
        vector<int> cursor(states); // @17
        vector<int> stack; // @18
        stack.push_back(k * n); // @19
        while (!stack.empty()) { // @20
            int state = stack.back(); // @21
            int left = state / n; // @22
            int u = state % n; // @23
            int j = cursor[state]; // @24
            if (left == 0) { // @25
                ways[state] = u == n - 1 ? 1 : 0; // @26
            }
            if (left > 0 && j < int(adj[u].size())) { // @28
                int child = (left - 1) * n + adj[u][j]; // @29
                if (done[child] == 0) { // @30
                    stack.push_back(child); // @31
                }
                else { // @33
                    ways[state] += ways[child]; // @34
                    cursor[state] += 1; // @35
                }
            }
            else { // @38
                done[state] = 1; // @39
                stack.pop_back(); // @40
            }
        }
        return ways[k * n]; // @43
    }
};
%%
int n=in.range(in.num(),2,10);
auto relation=in.grid();
in.check(int(relation.size())>=0 && int(relation.size())<=20 && (int(relation.size())==0 || int(relation[0].size())==2),"数据尺寸无效。");
for(auto& row:relation) for(int x:row) in.range(x,0,n-1);

int k=in.range(in.num(),1,5);
return s.numWays(n,relation,k);
