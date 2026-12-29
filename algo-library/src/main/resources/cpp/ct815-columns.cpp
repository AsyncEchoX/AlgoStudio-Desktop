class Solution {
public:
    vector<int> addToArrayForm(vector<int>& num, int k) { // @5

        string digits = to_string(k); // @7
        int n = max(num.size(),digits.size()); // @8
        vector<int> out(n+1); // @9
        for (int i=0;i<int(num.size());i++) { // @10
            out[n-i] = num[num.size()-1-i]; // @11
        }
        for (int i=0;i<int(digits.size());i++) { // @13
            int v = digits[digits.size()-1-i]-'0'; // @14
            out[n-i] += v; // @15
        }
        for (int i=n;i>0;i--) { // @17
            if (out[i]>=10) { // @18
                out[i] -= 10; // @19
                out[i-1]++; // @20
            }
        }
        if (out[0]==0) { // @23
            out.erase(out.begin()); // @24
        }
        return out; // @26
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,0,9);
in.check(a.size()==1 || a[0]!=0,"不得含有前导零。"); return s.addToArrayForm(a,in.range(in.num(),0,10000));
