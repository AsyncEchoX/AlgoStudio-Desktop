class Solution {
public:
    bool equationsPossible(vector<string>& equations) { // @5
        int n = int(equations.size()); // @6
        vector<vector<int>> link(26, vector<int>(26)); // @7
        for (int phase = 0; phase < 2; ++phase) { // @8
            for (int i = 0; i < n; ++i) { // @9
                string e = equations[i]; // @10
                bool equal = e[1] == '='; // @11
                if (equal == (phase == 0)) { // @12
                    int a = e[0] - 'a'; // @13
                    int b = e[3] - 'a'; // @14
                    if (equal) { // @15
                        link[a][b] = 1; // @16
                        link[b][a] = 1; // @17
                    }
                    else { // @19
                        vector<int> seen(26); // @20
                        seen[a] = 1; // @21
                        deque<int> q; // @22
                        q.push_back(a); // @23
                        while (!q.empty()) { // @24
                            int u = q.front(); q.pop_front(); // @25
                            for (int v = 0; v < 26; ++v) { // @26
                                if (link[u][v] == 1 && seen[v] == 0) { // @27
                                    seen[v] = 1; // @28
                                    q.push_back(v); // @29
                                }
                            }
                        }
                        if (seen[b] == 1) { // @33
                            return false; // @34
                        }
                    }
                }
            }
        }
        return true; // @40
    }
};
%%
auto a=in.words();
in.check(int(a.size()) >= 1 && int(a.size()) <= 18,"约束条数无效。");
for(auto& s0:a)in.check(regex_match(s0,regex("[a-z][!=]=[a-z]")),"约束格式不正确。");
return s.equationsPossible(a);
