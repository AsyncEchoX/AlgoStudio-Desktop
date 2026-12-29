class Solution {
public:
    string reformat(const string& s) { // @5
        int n = s.size(); // @6
        deque<char> alpha; // @7
        deque<char> nums; // @8
        for (char c:s) { // @9
            if (c>='a') { // @10
                alpha.push_back(c); // @11
            } else { // @12
                nums.push_back(c); // @13
            }
        }
        int letters = alpha.size(); // @16
        int digits = nums.size(); // @17
        if (abs(letters-digits)>1) { // @18
            return ""; // @19
        }
        bool first = letters>=digits; // @21
        string out; // @22
        for (int i=0;i<n;i++) { // @23
            if (first) { // @24
                out.push_back(alpha.front()); alpha.pop_front(); // @25
            } else { // @26
                out.push_back(nums.front()); nums.pop_front(); // @27
            }
            first = !first; // @29
        }
        return out; // @31
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return (ch>='a' && ch<='z') || (ch>='0' && ch<='9');}),"请输入长度为 1 至 40 的小写字母数字串。");
return s.reformat(a);
