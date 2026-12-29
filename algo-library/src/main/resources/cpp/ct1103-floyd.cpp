class Solution {
public:
    vector<vector<string>> findLadders(string begin, string end, vector<string>& words) { // @5
        int n = int(begin.size()); // @6
        vector<vector<string>> out; // @7
        vector<string> dict = words; // @8
        if (find(dict.begin(),dict.end(),end) == dict.end()) { // @9
            return out; // @10
        }
        if (find(dict.begin(),dict.end(),begin) == dict.end()) { // @12
            dict.push_back(begin); // @13
        }
        sort(dict.begin(),dict.end()); // @15
        int size = int(dict.size()); // @16
        int source = int(find(dict.begin(),dict.end(),begin)-dict.begin()); // @17
        int target = int(find(dict.begin(),dict.end(),end)-dict.begin()); // @18
        vector<vector<int>> dist(size, vector<int>(size)); // @19
        for (int i = 0; i < size; ++i) { // @20
            for (int j = 0; j < size; ++j) { // @21
                int diff = 0; // @22
                for (int k = 0; k < n; ++k) { // @23
                    if (dict[i][k] != dict[j][k]) { // @24
                        diff += 1; // @25
                    }
                }
                dist[i][j] = diff <= 1 ? diff : size; // @28
            }
        }
        for (int k = 0; k < size; ++k) { // @31
            for (int i = 0; i < size; ++i) { // @32
                for (int j = 0; j < size; ++j) { // @33
                    if (dist[i][k] + dist[k][j] < dist[i][j]) { // @34
                        dist[i][j] = dist[i][k] + dist[k][j]; // @35
                    }
                }
            }
        }
        if (dist[source][target] == size) { // @40
            return out; // @41
        }
        deque<vector<int>> q; // @43
        q.push_back({source}); // @44
        while (!q.empty()) { // @45
            auto path = q.front(); q.pop_front(); // @46
            int u = path.back(); // @47
            if (u == target) { // @48
                vector<string> row; // @49
                for (int v : path) { // @50
                    row.push_back(dict[v]); // @51
                }
                out.push_back(row); // @53
            }
            else { // @55
                for (int v = 0; v < size; ++v) { // @56
                    if (dist[u][v] == 1 && dist[v][target] + 1 == dist[u][target]) { // @57
                        auto extended = path; // @58
                        extended.push_back(v); // @59
                        q.push_back(extended); // @60
                    }
                }
            }
        }
        return out; // @65
    }
};
%%
auto a=in.line(),b=in.line();auto ws=in.words();
in.check(regex_match(a,regex("[a-z]{1,6}"))&&regex_match(b,regex("[a-z]{1,6}"))&&a.size()==b.size()&&a!=b&&ws.size()<=10&&set<string>(ws.begin(),ws.end()).size()==ws.size(),"首尾词或词典无效。");
for(auto& w:ws)in.check(regex_match(w,regex("[a-z]+"))&&w.size()==a.size(),"单词格式有误。");
return s.findLadders(a,b,ws);
