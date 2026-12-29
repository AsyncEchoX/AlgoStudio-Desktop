class Solution {
public:
    int maxLengthBetweenEqualCharacters(const string& s) { // @5
        int best = -1; // @6
        int n = s.size(); // @7
        for (int gap=n-1;gap>=1;gap--) { // @8
            for (int i=0;i+gap<n;i++) { // @9
                int j = i+gap; // @10
                if (s[i]==s[j]) { // @11
                    return gap-1; // @12
                }
            }
        }
        return best; // @16
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
return s.maxLengthBetweenEqualCharacters(a);
