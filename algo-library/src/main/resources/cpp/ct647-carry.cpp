class Solution {
public:
    vector<int> plusOne(vector<int>& digits) { // @5
        int n = int(digits.size()); // @6
        for (int i = n-1; i >= 0; i--) { // @7
            if (digits[i] < 9) { // @8
                digits[i]++; // @9
                return digits; // @10
            }
            digits[i] = 0; // @12
        }
        vector<int> out(n+1); // @14
        out[0] = 1; // @15
        return out; // @16
    }
};
%%
auto a=in.ints();
in.check(!a.empty() && a.size()<=80 && (a.size()==1 || a[0]!=0),"需要 1 至 80 位且无前导零。");
for(int x:a) in.range(x,0,9);
return s.plusOne(a);
