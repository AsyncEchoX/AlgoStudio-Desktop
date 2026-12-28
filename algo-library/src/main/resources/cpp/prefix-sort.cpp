class Solution {
public:
    string longestCommonPrefix(vector<string>& words) { // @5
        if (int(words.size()) == 0) { // @6
            return ""; // @7
        }
        sort(words.begin(), words.end()); // @9
        const string& first = words.front(); const string& last = words.back(); // @10
        int k = 0; // @11
        while (k < int(first.size()) && k < int(last.size()) && first[k] == last[k]) { // @12
            k++; // @13
        }
        return first.substr(0, k); // @15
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
