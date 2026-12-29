class Solution {
public:
    vector<string> letterCasePermutation(const string& s) { // @5
        int k = 0; // @6
        for (char c : s) { // @7
            if (isalpha(c)) { // @8
                k++; // @9
            }
        }
        vector<string> out; // @12
        for (int mask = 0; mask < (1 << k); mask++) { // @13
            int bit = k; // @14
            string text = s; // @15
            for (int i = 0; i < int(text.size()); i++) { // @16
                if (isalpha(text[i])) { // @17
                    bit--; // @18
                    text[i] = (mask & (1 << bit)) == 0 ? toupper(text[i]) : tolower(text[i]); // @19
                }
            }
            out.push_back(text); // @22
        }
        return out; // @24
    }
};
%%
string a=in.line();
in.check(!a.empty() && a.size()<=8 && all_of(a.begin(),a.end(),[](unsigned char c){return isalnum(c);}),"请输入 1 至 8 个字母和数字。");
return s.letterCasePermutation(a);
