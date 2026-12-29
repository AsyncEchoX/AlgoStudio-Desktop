class Solution {
public:
    string shiftingLetters(string s, const vector<int>& shifts) { // @5
        string a = s; // @6
        int n = int(shifts.size()); // @7
        int step = 0; // @8
        for (int i = n-1; i >= 0; i--) { // @9
            step = (step + shifts[i]) % 26; // @10
            int pos = (a[i]-'a'+step)%26; // @11
            a[i] = char('a'+pos); // @12
        }
        return a; // @14
    }
};
%%
auto s0=in.line();
auto a=in.ints();
in.check(!s0.empty() && s0.size()<=60 && a.size()==s0.size() && all_of(s0.begin(),s0.end(),[](char x){return x>='a' && x<='z';}),"需要等长的小写串和位移数组，长度 1 至 60。");
for(int x:a) in.range(x,0,1000000000);
return s.shiftingLetters(s0,a);
