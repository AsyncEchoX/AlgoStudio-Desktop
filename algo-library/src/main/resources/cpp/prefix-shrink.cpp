class Solution {
public:
    string longestCommonPrefix(vector<string>& words) { // @5
        if (int(words.size()) == 0) { // @6
            return ""; // @7
        }
        int len = int(words[0].size()); // @9
        for (int i = 1; i < int(words.size()) && len > 0; i++) { // @10
            const string& word = words[i]; // @11
            int j = 0; // @12
            while (j < len && j < int(word.size()) && words[0][j] == word[j]) { // @13
                j++; // @14
            }
            len = j; // @16
        }
        return words[0].substr(0, len); // @18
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
