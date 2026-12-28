class Solution {
public:
    vector<string> restoreIpAddresses(const string& s) { // @5
        vector<string> ans; // @6
        if (int(s.size()) < 4 || int(s.size()) > 12) { // @7
            return ans; // @8
        }
        vector<string> parts; // @10
        cut(s, 0, parts, ans); // @11
        return ans; // @12
    }

    void cut(const string& s, int start, vector<string>& parts, vector<string>& ans) { // @15
        int left = 4 - int(parts.size()); // @16
        if (left == 0) { // @17
            ans.push_back(parts[0] + "." + parts[1] + "." + parts[2] + "." + parts[3]); // @18
            return; // @19
        }
        int rest = int(s.size()) - start; // @21
        int low = max(1, rest - 3 * (left - 1)); // @22
        int high = min(3, rest - (left - 1)); // @23
        int value = 0; // @24
        for (int len = 1; len <= high; len++) { // @25
            if (len > 1 && s[start] == '0') { // @26
                return; // @27
            }
            value = value * 10 + s[start + len - 1] - '0'; // @29
            if (value > 255) { // @30
                return; // @31
            }
            if (len >= low) { // @33
                parts.push_back(s.substr(start, len)); // @34
                cut(s, start + len, parts, ans); // @35
                parts.pop_back(); // @36
            }
        }
        return; // @39
    }
};
%%
auto x=in.line();
in.check(!x.empty() && x.size()<=20 && x.find_first_not_of("0123456789")==string::npos,"请输入数字串");
return s.restoreIpAddresses(x);
