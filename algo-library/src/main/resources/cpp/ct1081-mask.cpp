class Solution {
public:
    string splitLoopedString(const vector<string>& strs) { // @5
        int n = int(strs.size()); // @6
        vector<string> rev(n); // @7
        for (int i = 0; i < n; ++i) { // @8
            rev[i] = string(strs[i].rbegin(), strs[i].rend()); // @9
        }
        string best = ""; // @11
        int size = 1 << n; // @12
        for (int mask = 0; mask < size; ++mask) { // @13
            string ring = ""; // @14
            for (int i = 0; i < n; ++i) { // @15
                if ((mask & (1 << i)) != 0) { // @16
                    ring += rev[i]; // @17
                } else { // @18
                    ring += strs[i]; // @19
                }
            }
            int length = int(ring.size()); // @22
            string twice = ring + ring; // @23
            for (int i = 0; i < length; ++i) { // @24
                string candidate = twice.substr(i, length); // @25
                if (candidate > best) { // @26
                    best = candidate; // @27
                }
            }
        }
        return best; // @31
    }
};
%%
auto a=in.words(); in.range(int(a.size()),1,8);
for(const auto& w:a) { in.range(int(w.size()),1,12); for(char ch:w) in.check(ch>='a' && ch<='z',"请检查单词字符。"); }
return s.splitLoopedString(a);
