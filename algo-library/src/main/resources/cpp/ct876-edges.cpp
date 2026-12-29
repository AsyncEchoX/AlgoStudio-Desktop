class Solution {
public:
    string encode(const string& s) { // @5
        int n = int(s.size()); // @6
        vector<vector<string>> edge(n + 1, vector<string>(n + 1)); // @7
        vector<string> path(n + 1); // @8
        for (int l = n - 1; l >= 0; --l) { // @9
            edge[l][l + 1] = s.substr(l, 1); // @10
            for (int j = l + 1; j <= n; ++j) { // @11
                path[j] = s.substr(l, j - l); // @12
            }
            for (int j = l + 1; j <= n; ++j) { // @14
                int width = j - l; // @15
                for (int r = j + 1; r <= n; ++r) { // @16
                    string label = edge[j][r]; // @17
                    if (!label.empty() && path[j].size() + label.size() < path[r].size()) { // @18
                        path[r] = path[j] + label; // @19
                    }
                }
                int r = j + width; // @22
                int count = 2; // @23
                while (r <= n && s.compare(l, width, s, r - width, width) == 0) { // @24
                    string label = to_string(count) + "[" + path[j] + "]"; // @25
                    if (int(label.size()) < int(path[r].size())) { // @26
                        edge[l][r] = label; // @27
                        path[r] = label; // @28
                    }
                    r += width; // @30
                    ++count; // @31
                }
            }
        }
        return path[n]; // @35
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,32);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.encode(a);
