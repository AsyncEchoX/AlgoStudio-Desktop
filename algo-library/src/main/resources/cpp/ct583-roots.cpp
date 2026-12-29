class Solution {
public:
    vector<vector<string>> accountsMerge(vector<vector<string>>& accounts) { // @5
        int n = int(accounts.size()); // @6
        vector<int> group(n); // @7
        vector<int> parent(n); // @8
        for (int i = 0; i < n; ++i) { // @9
            parent[i] = i; // @10
        }
        unordered_map<string, int> first; // @12
        for (int i = 0; i < n; ++i) { // @13
            int size = int(accounts[i].size()); // @14
            for (int j = 1; j < size; ++j) { // @15
                const auto& email = accounts[i][j]; // @16
                if (!first.contains(email)) { // @17
                    first[email] = i; // @18
                    continue; // @19
                }
                int other = first.at(email); // @21
                int a = i; // @22
                while (parent[a] != a) { // @23
                    a = parent[a]; // @24
                }
                int b = other; // @26
                while (parent[b] != b) { // @27
                    b = parent[b]; // @28
                }
                parent[max(a, b)] = min(a, b); // @30
            }
        }
        for (int i = 0; i < n; ++i) { // @33
            int r = i; // @34
            while (r != parent[r]) { // @35
                r = parent[r]; // @36
            }
            group[i] = r; // @38
        }
        vector<vector<string>> out; // @40
        for (int r = 0; r < n; ++r) { // @41
            if (group[r] == r) { // @42
                set<string> emails; // @43
                for (int i = 0; i < n; ++i) { // @44
                    if (group[i] == r) { // @45
                        int width = int(accounts[i].size()); // @46
                        for (int j = 1; j < width; ++j) { // @47
                            emails.insert(accounts[i][j]); // @48
                        }
                    }
                }
                vector<string> row; // @52
                row.push_back(accounts[r][0]); // @53
                row.insert(row.end(), emails.begin(), emails.end()); // @54
                out.push_back(row); // @55
            }
        }
        return out; // @58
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
