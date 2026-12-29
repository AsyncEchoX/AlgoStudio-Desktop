class Solution {
public:
    string getHint(const string& secret, const string& guess) { // @5
        int a = 0, b = 0; // @6
        vector<int> left(10), right(10); // @7
        for (int i = 0; i < int(secret.size()); i++) { // @8
            int x = secret[i] - '0'; // @9
            int y = guess[i] - '0'; // @10
            if (x == y) { // @11
                a++; // @12
            } else { // @13
                left[x]++; // @14
                right[y]++; // @15
            }
        }
        for (int d = 0; d < 10; d++) { // @18
            b += min(left[d], right[d]); // @19
        }
        return to_string(a) + "A" + to_string(b) + "B"; // @21
    }
};
%%
string a=in.line(), b=in.line();
in.check(!a.empty() && a.size()<=40 && a.size()==b.size() && a.find_first_not_of("0123456789")==string::npos && b.find_first_not_of("0123456789")==string::npos, "请输入等长数字串。");
return s.getHint(a,b);
