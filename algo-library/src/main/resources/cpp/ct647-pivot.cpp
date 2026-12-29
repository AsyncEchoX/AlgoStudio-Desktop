class Solution {
public:
    vector<int> plusOne(vector<int>& digits) { // @5
        int n = int(digits.size()); // @6
        int pivot = -1; // @7
        for (int i = 0; i < n; i++) { // @8
            if (digits[i] != 9) { // @9
                pivot = i; // @10
            }
        }
        if (pivot >= 0) { // @13
            vector<int> result(n); // @14
            for (int i = 0; i < pivot; i++) { // @15
                result[i] = digits[i]; // @16
            }
            result[pivot] = digits[pivot]+1; // @18
            return result; // @19
        }
        vector<int> out(n+1); // @21
        out[0] = 1; // @22
        return out; // @23
    }
};
%%
auto a=in.ints();
in.check(!a.empty() && a.size()<=80 && (a.size()==1 || a[0]!=0),"需要 1 至 80 位且无前导零。");
for(int x:a) in.range(x,0,9);
return s.plusOne(a);
