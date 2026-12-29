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
        int frontier = seen; // @25
        while (frontier != 0) { // @26
            int snapshot = frontier; // @27
            vector<int> part(2); // @28
            vector<thread> jobs; // @29
            for (int worker = 0; worker < 2; ++worker) { // @30
                int p = worker; // @31
                jobs.emplace_back([&, p]() { // @32
                    int found = 0; // @33
                    for (int u = 0; u < n; ++u) { // @34
                        if (u % 2 == p && (snapshot & (1 << u)) != 0) { // @35
                            found |= adj[u]; // @36
                        }
                    }
                    part[p] = found; // @39
                }); // @40
            }
            for (int id = 0; id < 2; ++id) { // @42
                jobs[id].join(); // @43
            }
            int found = 0; // @45
            for (int id = 0; id < 2; ++id) { // @46
                found |= part[id]; // @47
            }
            frontier = found & (found ^ seen); // @49
            seen |= frontier; // @50
        }
        vector<string> out; // @52
        for (int i = 0; i < n; ++i) { // @53
            if ((seen & (1 << i)) != 0) { // @54
                out.push_back(urls[i]); // @55
            }
        }
        return out; // @58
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
