class Solution {
public:
    string shortestCommonSupersequence(const string& str1, const string& str2) { // @5
        int m = int(str1.size()); // @6
        int n = int(str2.size()); // @7
        vector<vector<int>> dist(m + 1, vector<int>(n + 1)); // @8
        vector<vector<string>> path(m + 1, vector<string>(n + 1)); // @9
        vector<int> queue((m + 1) * (n + 1)); // @10
        int head = 0; // @11
        int tail = 1; // @12
        dist[0][0] = 1; // @13
        path[0][0] = ""; // @14
        while (head < tail) { // @15
            int code = queue[head]; // @16
            ++head; // @17
            int i = code / (n + 1); // @18
            int j = code % (n + 1); // @19
            for (int c = 0; c < 26; ++c) { // @20
                char ch = char('a' + c); // @21
                int x = i; // @22
                int y = j; // @23
                if (i < m && str1[i] == ch) { // @24
                    ++x; // @25
                }
                if (j < n && str2[j] == ch) { // @27
                    ++y; // @28
                }
                if (dist[x][y] == 0) { // @30
                    dist[x][y] = dist[i][j] + 1; // @31
                    path[x][y] = path[i][j] + ch; // @32
                    queue[tail] = x * (n + 1) + y; // @33
                    ++tail; // @34
                }
            }
        }
        return path[m][n]; // @38
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,12);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,12);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.shortestCommonSupersequence(a, b);
