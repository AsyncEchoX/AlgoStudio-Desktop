class Solution {
public:
    int uniqueLetterString(const string& s) { // @5
        int n = s.size(); // @6
        int ans = 0; // @7
        vector<int> left(n); // @8
        vector<int> last(26); // @9
        fill(last.begin(),last.end(),-1); // @10
        for (int i=0;i<n;i++) { // @11
            int c = s[i]-'A'; // @12
            left[i] = i-last[c]; // @13
            last[c] = i; // @14
        }
        fill(last.begin(),last.end(),n); // @16
        for (int i=n-1;i>=0;i--) { // @17
            int c = s[i]-'A'; // @18
            int right = last[c]-i; // @19
            ans += left[i]*right; // @20
            last[c] = i; // @21
        }
        return ans; // @23
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=50 && all_of(a.begin(),a.end(),[](char ch){return ch>='A' && ch<='Z';}),"请输入长度为 1 至 50 的大写字母串。");
return s.uniqueLetterString(a);
