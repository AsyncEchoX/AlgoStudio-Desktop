class Solution {
public:
    vector<string> crawl(vector<string>& urls, vector<vector<int>>& links, int start) { // @5
        int n = int(urls.size()); // @6
        vector<string> host(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            string url = urls[i]; // @9
            auto end = url.find('/', 7); // @10
            if (end == string::npos) { // @11
                end = url.size(); // @12
            }
            host[i] = url.substr(7, end - 7); // @14
        }
        vector<int> seen(n); // @16
        seen[start] = 1; // @17
        deque<int> q; // @18
        q.push_back(start); // @19
        while (!q.empty()) { // @20
            int u = q.front(); q.pop_front(); // @21
            for (auto& p : links) { // @22
                if (p[0] == u) { // @23
                    int v = p[1]; // @24
                    if (seen[v] == 0 && host[v] == host[start]) { // @25
                        seen[v] = 1; // @26
                        q.push_back(v); // @27
                    }
                }
            }
        }
        vector<string> out; // @32
        for (int i = 0; i < n; ++i) { // @33
            if (seen[i] == 1) { // @34
                out.push_back(urls[i]); // @35
            }
        }
        return out; // @38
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
