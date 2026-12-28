class Solution {
public:
    string longestCommonPrefix(const vector<string>& words) { // @5
        if (int(words.size()) == 0) { // @6
            return ""; // @7
        }
        const string& base = words[0]; // @9
        if (int(words.size()) == 1) { // @10
            return base; // @11
        }
        for (int col = 0; col < int(base.size()); col++) { // @13
            char ch = base[col]; // @14
            for (int i = 1; i < int(words.size()); i++) { // @15
                const string& s = words[i]; // @16
                if (col == int(s.size()) || s[col] != ch) { // @17
                    return base.substr(0, col); // @18
                }
            }
        }
        return base; // @22
    }
};
%%
auto a=in.words();
in.check(a.size()<=32,"最多 32 个单词");
for(auto& x:a) {
    if(x=="\"\"") x="";
    in.check(x.size()<=80 && x.find_first_not_of("abcdefghijklmnopqrstuvwxyz")==string::npos,"每项限 80 个小写字母");
}
return s.longestCommonPrefix(a);
