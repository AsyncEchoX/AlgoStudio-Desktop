class Solution {
public:
    string reverseVowels(string s) { // @5
        string vowels = "aeiouAEIOU"; // @6
        string a = s; // @7
        vector<char> stack; // @8
        for (char c : a) { // @9
            if (vowels.find(c) != string::npos) { // @10
                stack.push_back(c); // @11
            }
        }
        for (int i = 0; i < int(a.size()); i++) { // @14
            if (vowels.find(a[i]) != string::npos) { // @15
                a[i] = stack.back(); // @16
                stack.pop_back(); // 删除已使用的元音。
            }
        }
        return a; // @19
    }
};
%%
string a=in.line();
in.check(a.size()<=80 && all_of(a.begin(),a.end(),[](unsigned char c){return c>=32 && c<=126;}),"请输入至多 80 个可打印 ASCII 字符。");
return s.reverseVowels(a);
