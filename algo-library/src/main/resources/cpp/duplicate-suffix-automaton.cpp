class Solution {
public:
    string longestDupSubstring(const string& text) { // @5
        int n = int(text.size()); // @6
        if (n < 2) { // @7
            return ""s; // @8
        }
        vector<vector<int>> go = vector<vector<int>>(2 * n, vector<int>(26)); // @10
        vector<int> link = vector<int>(2 * n); // @11
        vector<int> length = vector<int>(2 * n); // @12
        vector<int> times = vector<int>(2 * n); // @13
        vector<int> first = vector<int>(2 * n); // @14
        link[0] = -1; // @15
        int size = 1; // @16
        int last = 0; // @17
        for (int i = 0; i < n; ++i) { // @18
            int ch = text[i] - 'a'; // @19
            int cur = size; // @20
            size += 1; // @21
            length[cur] = length[last] + 1; // @22
            first[cur] = i; // @23
            times[cur] = 1; // @24
            int p = last; // @25
            while (p >= 0 && go[p][ch] == 0) { // @26
                go[p][ch] = cur; // @27
                p = link[p]; // @28
            }
            if (p < 0) { // @30
                link[cur] = 0; // @31
            } else { // @32
                int q = go[p][ch]; // @33
                if (length[p] + 1 == length[q]) { // @34
                    link[cur] = q; // @35
                } else { // @36
                    int cloneNode = size; // @37
                    size += 1; // @38
                    length[cloneNode] = length[p] + 1; // @39
                    go[cloneNode] = go[q]; // @40
                    first[cloneNode] = first[q]; // @41
                    link[cloneNode] = link[q]; // @42
                    while (p >= 0 && go[p][ch] == q) { // @43
                        go[p][ch] = cloneNode; // @44
                        p = link[p]; // @45
                    }
                    link[q] = cloneNode; // @47
                    link[cur] = cloneNode; // @48
                }
            }
            last = cur; // @51
        }
        vector<int> buckets = vector<int>(n + 1); // @53
        for (int v = 0; v < size; ++v) { // @54
            buckets[length[v]] += 1; // @55
        }
        for (int i = 1; i < n + 1; ++i) { // @57
            buckets[i] += buckets[i - 1]; // @58
        }
        vector<int> order = vector<int>(size); // @60
        for (int v = 0; v < size; ++v) { // @61
            buckets[length[v]] -= 1; // @62
            order[buckets[length[v]]] = v; // @63
        }
        int best = 0; // @65
        int start = 0; // @66
        for (int i = size - 1; i > 0; --i) { // @67
            int v = order[i]; // @68
            times[link[v]] += times[v]; // @69
            int pos = first[v] - length[v] + 1; // @70
            if (times[v] >= 2 && (length[v] > best || length[v] == best && pos < start)) { // @71
                start = pos; // @72
                best = length[v]; // @73
            }
        }
        return text.substr(start, (start + best) - start); // @76
    }
};
%%
auto text = in.line();
in.check(0 <= int(text.size()) && int(text.size()) <= 24, "text 长度应在 0 到 24 之间。"s);
for (char symbol : text) {
    in.check("abcdefghijklmnopqrstuvwxyz"s.find(symbol) != string::npos, "请对照题目限定的字符范围输入。"s);
}
return s.longestDupSubstring(text);
