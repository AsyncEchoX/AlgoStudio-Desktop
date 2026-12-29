class Solution {
public:
    vector<vector<string>> accountsMerge(vector<vector<string>>& accounts) { // @5
        int n = int(accounts.size()); // @6
        vector<int> group(n); // @7
        vector<vector<int>> adj; // @8
        for (int i = 0; i < n; ++i) { // @9
            adj.emplace_back(); // @10
            group[i] = -1; // @11
        }
        unordered_map<string, int> first; // @13
        for (int i = 0; i < n; ++i) { // @14
            int size = int(accounts[i].size()); // @15
            for (int j = 1; j < size; ++j) { // @16
                const auto& email = accounts[i][j]; // @17
                if (!first.contains(email)) { // @18
                    first[email] = i; // @19
                    continue; // @20
                }
                int other = first.at(email); // @22
                adj[i].push_back(other); // @23
                adj[other].push_back(i); // @24
            }
        }
        deque<int> q; // @27
        for (int root = 0; root < n; ++root) { // @28
            if (group[root] == -1) { // @29
                group[root] = root; // @30
                q.push_back(root); // @31
                while (!q.empty()) { // @32
                    int u = q.front(); q.pop_front(); // @33
                    for (int v : adj[u]) { // @34
                        if (group[v] == -1) { // @35
                            group[v] = root; // @36
                            q.push_back(v); // @37
                        }
                    }
                }
            }
        }
        vector<vector<string>> out; // @43
        for (int r = 0; r < n; ++r) { // @44
            if (group[r] == r) { // @45
                set<string> emails; // @46
                for (int i = 0; i < n; ++i) { // @47
                    if (group[i] == r) { // @48
                        int width = int(accounts[i].size()); // @49
                        for (int j = 1; j < width; ++j) { // @50
                            emails.insert(accounts[i][j]); // @51
                        }
                    }
                }
                vector<string> row; // @55
                row.push_back(accounts[r][0]); // @56
                row.insert(row.end(), emails.begin(), emails.end()); // @57
                out.push_back(row); // @58
            }
        }
        return out; // @61
    }
};
%%
int n = in.range(in.num(), 1, 12);
vector<vector<string>> accounts;
map<string, string> owners;
for (int i = 0; i < n; ++i) {
    auto row = in.words();
    in.check(2 <= row.size() && row.size() <= 7 && regex_match(row[0], regex("[A-Za-z]{1,12}")), "检查姓名与邮箱数量。");
    for (int j = 1; j < int(row.size()); ++j) {
        in.check(regex_match(row[j], regex("[a-z0-9]{1,8}@[a-z]{1,8}[.]com")), "邮箱格式无效。");
        in.check(!owners.contains(row[j]) || owners.at(row[j]) == row[0], "同一邮箱的姓名应一致。");
        owners[row[j]] = row[0];
    }
    accounts.push_back(row);
}
return s.accountsMerge(accounts);
