class Solution {
public:
    int maxLengthBetweenEqualCharacters(const string& s) { // @5
        int best = -1; // @6
        int n = s.size(); // @7
        vector<int> first(26); // @8
        fill(first.begin(),first.end(),-1); // @9
        for (int i=0;i<n;i++) { // @10
            int k = s[i]-'a'; // @11
            if (first[k]<0) { // @12
                first[k] = i; // @13
            } else { // @14
                best = max(best,i-first[k]-1); // @15
            }
        }
        return best; // @18
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
return s.maxLengthBetweenEqualCharacters(a);
