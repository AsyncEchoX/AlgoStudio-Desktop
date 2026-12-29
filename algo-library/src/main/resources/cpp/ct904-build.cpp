class Solution {
public:
    bool isStrobogrammatic(const string& num) { // @5
        int n = int(num.size()); // @6
        string table = "01????9?86"; // @7
        string rotated(n, '?'); // @8
        for (int i = 0; i < n; ++i) { // @9
            int j = n - 1 - i; // @10
            int digit = num[j] - '0'; // @11
            char ch = table[digit]; // @12
            if (ch == '?') { // @13
                return false; // @14
            }
            rotated[i] = ch; // @16
        }
        return num == rotated; // @18
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,50);
for(char ch:a) in.check(string("0123456789").find(ch)!=string::npos,"请检查字符串字符。");
in.check(a.size()==1 || a[0]!='0',"不能有前导零。");
return s.isStrobogrammatic(a);
