class Solution {
public:
    vector<string> letterCasePermutation(const string& s) { // @5
        vector<string> out{""}; // @6
        for (char c : s) { // @7
            vector<string> next; // @8
            for (const auto& p : out) { // @9
                next.push_back(p + char(toupper(c))); // @10
                if (isalpha(c)) { // @11
                    next.push_back(p + char(tolower(c))); // @12
                }
            }
            out = move(next); // @15
        }
        return out; // @17
    }
};
%%
string a=in.line();
in.check(!a.empty() && a.size()<=8 && all_of(a.begin(),a.end(),[](unsigned char c){return isalnum(c);}),"请输入 1 至 8 个字母和数字。");
return s.letterCasePermutation(a);
