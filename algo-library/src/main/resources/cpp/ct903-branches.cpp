class Solution {
public:
    vector<string> crawl(vector<string>& urls, vector<vector<int>>& links, int start) { // @5
        int n = int(urls.size()); // @6
        vector<string> host(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            string t = urls[i]; // @9
            auto end = t.find('/', 7); // @10
            if (end == string::npos) { // @11
                end = t.size(); // @12
            }
            host[i] = t.substr(7, end - 7); // @14
        }
        vector<int> adj(n); // @16
        for (auto& e : links) { // @17
            int src = e[0]; // @18
            int dst = e[1]; // @19
            if (host[src] == host[start] && host[dst] == host[start]) { // @20
                adj[src] |= 1 << dst; // @21
            }
        }
        int seen = 1 << start; // @24
        vector<int> part(2); // @25
        vector<thread> jobs; // @26
        for (int worker = 0; worker < 2; ++worker) { // @27
            int p = worker; // @28
            jobs.emplace_back([&, p]() { // @29
                int local = 1 << start; // @30
                vector<int> stack; // @31
                for (int v = 0; v < n; ++v) { // @32
                    if (v != start && v % 2 == p && (adj[start] & (1 << v)) != 0) { // @33
                        local |= 1 << v; // @34
                        stack.push_back(v); // @35
                    }
                }
                while (!stack.empty()) { // @38
                    int u = stack.back(); stack.pop_back(); // @39
                    for (int v = 0; v < n; ++v) { // @40
                        if ((adj[u] & (1 << v)) != 0 && (local & (1 << v)) == 0) { // @41
                            local |= 1 << v; // @42
                            stack.push_back(v); // @43
                        }
                    }
                }
                part[p] = local; // @47
            }); // @48
        }
        for (int id = 0; id < 2; ++id) { // @50
            jobs[id].join(); // @51
        }
        int found = 0; // @53
        for (int id = 0; id < 2; ++id) { // @54
            found |= part[id]; // @55
        }
        seen |= found; // @57
        vector<string> out; // @58
        for (int i = 0; i < n; ++i) { // @59
            if ((seen & (1 << i)) != 0) { // @60
                out.push_back(urls[i]); // @61
            }
        }
        return out; // @64
    }
};
%%
auto w=in.words();auto e=in.grid();int n=int(w.size());
in.check(n>=1 && n<=12 && int(set<string>(w.begin(),w.end()).size())==n,"网页数量或唯一性无效。");
for(auto& x:w)in.check(x.size()<=80 && regex_match(x,regex("http:[/][/][a-z0-9]+([.-][a-z0-9]+)*(/[a-z0-9_./-]*)?")),"网址无效。");
in.check(int(e.size()) <= 24 && (int(e.size()) == 0 || int(e[0].size()) == 2),"链接矩阵格式无效。");
for(auto& p:e)for(int x:p)in.range(x,0,n-1);
int start=in.range(in.num(),0,n-1);
return s.crawl(w,e,start);
