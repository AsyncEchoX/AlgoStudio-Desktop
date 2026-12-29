class Solution {
public:
    string reverseVowels(string s) { // @5
        string vowels = "aeiouAEIOU"; // @6
        string a = s; // @7
        int l = 0, r = int(a.size()) - 1; // @8
        while (l < r) { // @9
            if (vowels.find(a[l]) == string::npos) { // @10
                l++; // @11
            } else if (vowels.find(a[r]) == string::npos) { // @12
                r--; // @13
            } else { // @14
                char tmp = a[l]; // @15
                a[l] = a[r]; // @16
                a[r] = tmp; // @17
                l++; // @18
                r--; // @19
            }
        }
        return a; // @22
    }
};
%%
string a=in.line();
in.check(a.size()<=80 && all_of(a.begin(),a.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 80 个可打印 ASCII 字符。");
return s.reverseVowels(a);
