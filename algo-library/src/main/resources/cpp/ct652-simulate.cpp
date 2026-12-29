class Solution {
public:
    string shiftingLetters(string s, const vector<int>& shifts) { // @5
        string a = s; // @6
        int n = int(shifts.size()); // @7
        for (int i = 0; i < n; i++) { // @8
            int step = shifts[i]%26; // @9
            for (int j = 0; j <= i; j++) { // @10
                int pos = (a[j]-'a'+step)%26; // @11
                a[j] = char('a'+pos); // @12
            }
        }
        return a; // @15
    }
};
%%
auto s0=in.line();
auto a=in.ints();
in.check(!s0.empty() && s0.size()<=60 && a.size()==s0.size() && all_of(s0.begin(),s0.end(),[](char x){return x>='a' && x<='z';}),"需要等长的小写串和位移数组，长度 1 至 60。");
for(int x:a) in.range(x,0,1000000000);
return s.shiftingLetters(s0,a);
