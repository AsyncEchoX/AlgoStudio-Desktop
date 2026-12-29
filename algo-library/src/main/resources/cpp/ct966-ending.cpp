class Solution {
public:
    int uniqueLetterString(const string& s) { // @5
        int n = s.size(); // @6
        int ans = 0; // @7
        vector<int> pos(26); // @8
        vector<int> part(26); // @9
        int ending = 0; // @10
        for (int i=0;i<n;i++) { // @11
            int c = s[i]-'A'; // @12
            ending -= part[c]; // @13
            part[c] = i+1-pos[c]; // @14
            ending += part[c]; // @15
            pos[c] = i+1; // @16
            ans += ending; // @17
        }
        return ans; // @19
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=50 && all_of(a.begin(),a.end(),[](char ch){return ch>='A' && ch<='Z';}),"请输入长度为 1 至 50 的大写字母串。");
return s.uniqueLetterString(a);
