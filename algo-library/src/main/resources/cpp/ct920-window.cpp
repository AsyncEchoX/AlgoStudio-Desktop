class Solution {
public:
    int balancedString(const string& s) { // @5
        int n = int(s.size()); // @6
        string letters = "QWER"; // @7
        int quota = n / 4; // @8
        vector<int> outside(4); // @9
        for (int i = 0; i < n; ++i) { // @10
            int id = int(letters.find(s[i])); // @11
            ++outside[id]; // @12
        }
        if (outside[0] == quota && outside[1] == quota && outside[2] == quota && outside[3] == quota) { // @14
            return 0; // @15
        }
        int left = 0; // @17
        int best = n; // @18
        for (int right = 0; right < n; ++right) { // @19
            int add = int(letters.find(s[right])); // @20
            --outside[add]; // @21
            while (outside[0] <= quota && outside[1] <= quota && outside[2] <= quota && outside[3] <= quota) { // @22
                best = min(best, right - left + 1); // @23
                int drop = int(letters.find(s[left])); // @24
                ++outside[drop]; // @25
                ++left; // @26
            }
        }
        return best; // @29
    }
};
%%
auto a=in.line(); in.range(int(a.size()),4,64);
for(char ch:a) in.check(string("QWER").find(ch)!=string::npos,"请检查字符串字符。");
in.check(a.size()%4==0,"长度必须是四的倍数。");
return s.balancedString(a);
