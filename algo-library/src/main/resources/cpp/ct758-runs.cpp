class Solution {
public:
    string countAndSay(int n) { // @5
        vector<char> digits{'1'}; // @6
        vector<int> counts{1}; // @7
        for (int t=1; t<n; t++) { // @8
            vector<char> next; // @9
            vector<int> sizes; // @10
            for (int i=0;i<int(counts.size());i++) { // @11
                string part = to_string(counts[i])+digits[i]; // @12
                for (char c : part) { // @13
                    int last = int(next.size())-1; // @14
                    if (last>=0 && next[last]==c) { // @15
                        sizes[last]++; // @16
                    } else { // @17
                        next.push_back(c); // @18
                        sizes.push_back(1); // @19
                    }
                }
            }
            digits = next; // @23
            counts = sizes; // @24
        }
        string out; // @26
        for (int i=0;i<int(counts.size());i++) { // @27
            out += string(counts[i],digits[i]); // @28
        }
        return out; // @30
    }
};
%%
return s.countAndSay(in.range(in.num(),1,12));
