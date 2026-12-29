class Solution {
public:
    string splitLoopedString(const vector<string>& strs) { // @5
        int n = int(strs.size()); // @6
        vector<string> rev(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            rev[i] = string(strs[i].rbegin(), strs[i].rend()); // @9
        }
        string best = ""; // @11
        for (int i = 0; i < n; ++i) { // @12
            string buf; // @13
            for (int step = 1; step < n; ++step) { // @14
                int j = (i + step) % n; // @15
                string pick = max(strs[j], rev[j]); // @16
                buf += pick; // @17
            }
            string middle = buf; // @19
            for (int side = 0; side < 2; ++side) { // @20
                string part = side == 0 ? strs[i] : rev[i]; // @21
                for (int j = 0; j < int(part.size()); ++j) { // @22
                    string candidate = part.substr(j) + middle + part.substr(0, j); // @23
                    if (candidate > best) { // @24
                        best = candidate; // @25
                    }
                }
            }
        }
        return best; // @30
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,8);
for(const auto& w:a) { in.range(int(w.size()),1,12); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
return s.splitLoopedString(a);
