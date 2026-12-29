class Solution {
public:
    string alienOrder(vector<string>& words) { // @5
        int n = int(words.size()); // @6
        vector<int> seen(26); // @7
        for (const string& w : words) { // @8
            for (char c : w) { // @9
                seen[c - 'a'] = 1; // @10
            }
        }
        string letters; // @13
        for (int i = 0; i < 26; ++i) { // @14
            if (seen[i] == 1) { // @15
                letters += char('a' + i); // @16
            }
        }
        int m = int(letters.size()); // @19
        vector<int> need(m); // @20
        for (int i = 1; i < n; ++i) { // @21
            const auto& a = words[i-1]; const auto& b = words[i]; // @22
            int j = 0; // @23
            while (j < int(a.size()) && j < int(b.size()) && a[j] == b[j]) { // @24
                ++j; // @25
            }
            if (j == int(b.size()) && j < int(a.size())) { // @27
                return ""; // @28
            }
            if (j < int(b.size()) && j < int(a.size())) { // @30
                int u = int(letters.find(a[j])); // @31
                int v = int(letters.find(b[j])); // @32
                need[v] |= 1 << u; // @33
            }
        }
        int full = (1 << m) - 1; // @36
        string out; // @37
        int used = 0; // @38
        while (used != full) { // @39
            int pick = -1; // @40
            for (int k = 0; k < m; ++k) { // @41
                if ((used & (1 << k)) == 0 && (used & need[k]) == need[k]) { // @42
                    pick = k; // @43
                    break; // @44
                }
            }
            if (pick < 0) { // @47
                return ""; // @48
            }
            out += letters[pick]; // @50
            used |= 1 << pick; // @51
        }
        return out; // @53
    }
};
%%
auto words = in.words();
in.range(int(words.size()), 1, 12);
set<char> letters;
for (const auto& w : words) {
    in.range(int(w.size()), 1, 12);
    for (char c : w) {
        in.check('a' <= c && c <= 'z', "需要小写字母。");
        letters.insert(c);
    }
}
in.check(letters.size() <= 7, "最多 7 种字母。");
return s.alienOrder(words);
