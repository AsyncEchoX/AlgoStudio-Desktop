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
        vector<vector<int>> edge(size, vector<int>(size)); // @19
        for (int i = 0; i < size; ++i) { // @20
            for (int j = 0; j < size; ++j) { // @21
                int diff = 0; // @22
                for (int k = 0; k < n; ++k) { // @23
                    if (dict[i][k] != dict[j][k]) { // @24
                        diff += 1; // @25
                    }
                }
                if (diff == 1) { // @28
                    edge[i][j] = 1; // @29
                }
            }
        }
        vector<int> dist(size); // @33
        for (int i = 0; i < size; ++i) { // @34
            dist[i] = size; // @35
        }
        dist[source] = 0; // @37
        int limit = size; // @38
        deque<vector<int>> q; // @39
        q.push_back({source}); // @40
        while (!q.empty()) { // @41
            auto path = q.front(); q.pop_front(); // @42
            int u = path.back(); // @43
            int steps = int(path.size()) - 1; // @44
            if (steps > limit) { // @45
                break; // @46
            }
            if (u == target) { // @48
                limit = steps; // @49
                vector<string> row; // @50
                for (int v : path) { // @51
                    row.push_back(dict[v]); // @52
                }
                out.push_back(row); // @54
            }
            else { // @56
                for (int v = 0; v < size; ++v) { // @57
                    if (steps < limit && edge[u][v] == 1 && steps + 1 <= dist[v]) { // @58
                        dist[v] = steps + 1; // @59
                        auto extended = path; // @60
                        extended.push_back(v); // @61
                        q.push_back(extended); // @62
                    }
                }
            }
        }
        return out; // @67
    }
};
%%
auto a=in.line(),b=in.line();auto ws=in.words();
in.check(regex_match(a,regex("[a-z]{1,6}"))&&regex_match(b,regex("[a-z]{1,6}"))&&a.size()==b.size()&&a!=b&&ws.size()<=10&&set<string>(ws.begin(),ws.end()).size()==ws.size(),"首尾词或词典无效。");
for(auto& w:ws)in.check(regex_match(w,regex("[a-z]+"))&&w.size()==a.size(),"单词格式有误。");
return s.findLadders(a,b,ws);
