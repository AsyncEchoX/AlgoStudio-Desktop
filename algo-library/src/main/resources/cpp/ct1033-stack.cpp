class Solution {
public:
    string reverseOnlyLetters(string s) { // @5
        int n = int(s.size()); // @6
        string a = s; // @7
        vector<char> stack; // @8
        for (int i = 0; i < n; ++i) { // @9
            if ((a[i] >= 'A' && a[i] <= 'Z') || (a[i] >= 'a' && a[i] <= 'z')) { // @10
                stack.push_back(a[i]); // @11
            }
        }
        for (int i = 0; i < n; ++i) { // @14
            if ((a[i] >= 'A' && a[i] <= 'Z') || (a[i] >= 'a' && a[i] <= 'z')) { // @15
                a[i] = stack.back(); stack.pop_back(); // @16
            }
        }
        return a; // @19
    }
};
%%
auto t=in.line();
in.check(regex_match(t,regex("[!#-z]{1,64}")),"文本无效。");
return s.reverseOnlyLetters(t);
