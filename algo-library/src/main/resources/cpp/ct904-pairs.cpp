class Solution {
public:
    bool isStrobogrammatic(const string& num) { // @5
        int n = int(num.size()); // @6
        int left = 0; // @7
        int right = n - 1; // @8
        while (left <= right) { // @9
            char x = num[left]; // @10
            char y = num[right]; // @11
            bool same = x == y && (x == '0' || x == '1' || x == '8'); // @12
            bool swap = (x == '6' && y == '9') || (x == '9' && y == '6'); // @13
            if (!same && !swap) { // @14
                return false; // @15
            }
            ++left; // @17
            --right; // @18
        }
        return true; // @20
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,50);
for(char ch:a) in.check(string("0123456789").find(ch)!=string::npos,"请检查字符串字符。");
in.check(a.size()==1 || a[0]!='0',"不能有前导零。");
return s.isStrobogrammatic(a);
