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
        vector<vector<int>> reach(n, vector<int>(n)); // @16
        vector<int> local(n); // @17
        for (int i = 0; i < n; ++i) { // @18
            if (host[i] == host[start]) { // @19
                local[i] = 1; // @20
                reach[i][i] = 1; // @21
            }
        }
        for (auto& p : links) { // @24
            if (local[p[0]] == 1 && local[p[1]] == 1) { // @25
                reach[p[0]][p[1]] = 1; // @26
            }
        }
        for (int k = 0; k < n; ++k) { // @29
            for (int i = 0; i < n; ++i) { // @30
                for (int j = 0; j < n; ++j) { // @31
                    if (reach[i][k] == 1 && reach[k][j] == 1 && reach[i][j] == 0) { // @32
                        reach[i][j] = 1; // @33
                    }
                }
            }
        }
        vector<string> out; // @38
        for (int i = 0; i < n; ++i) { // @39
            if (reach[start][i] == 1) { // @40
                out.push_back(urls[i]); // @41
            }
        }
        return out; // @44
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
