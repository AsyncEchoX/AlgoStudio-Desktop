class Solution {
public:
    string countAndSay(int n) { // @5
        string s = "1"; // @6
        for (int t=1; t<n; t++) { // @7
            string out; // @8
            int i = 0; // @9
            while (i<int(s.size())) { // @10
                int j = i+1; // @11
                while (j<int(s.size()) && s[j]==s[i]) { // @12
                    j++; // @13
                }
                out += to_string(j-i)+s[i]; // @15
                i = j; // @16
            }
            s = out; // @18
        }
        return s; // @20
    }
};
%%
return s.countAndSay(in.range(in.num(),1,12));
