class Solution {
public:
    vector<string> restoreIpAddresses(const string& s) { // @5
        int n = int(s.size()); // @6
        vector<string> ans; // @7
        for (int i = 1; i <= 3 && i < n; i++) { // @8
            for (int j = i + 1; j <= i + 3 && j < n; j++) { // @9
                for (int k = j + 1; k <= j + 3 && k < n; k++) { // @10
                    if (n - k > 3) continue; // @11
                    string a = s.substr(0,i), b = s.substr(i,j-i); // @12
                    string c = s.substr(j,k-j), d = s.substr(k); // @13
                    if (valid(a) && valid(b) && valid(c) && valid(d)) { // @14
                        ans.push_back(a + "." + b + "." + c + "." + d); // @15
                    }
                }
            }
        }
        return ans; // @20
    }
    bool valid(const string& part) { // @22
        return (part.size()==1 || part[0]!='0') && stoi(part)<=255; // @23
    }
};
%%
auto x=in.line();
in.check(!x.empty() && x.size()<=20 && x.find_first_not_of("0123456789")==string::npos,"请输入数字串");
return s.restoreIpAddresses(x);
