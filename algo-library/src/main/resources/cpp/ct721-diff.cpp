class Solution {
public:
    bool buddyStrings(const string& a,const string& b) { // @5
        int n = int(a.size()); // @6
        if (n != int(b.size())) { // @7
            return false; // @8
        }
        vector<int> diff; // @10
        set<char> seen; // @11
        bool repeat = false; // @12
        for (int i = 0; i < n; i++) { // @13
            char c = a[i]; // @14
            if (seen.count(c)) { // @15
                repeat = true; // @16
            }
            seen.insert(c); // @18
            if (c != b[i]) { // @19
                diff.push_back(i); // @20
            }
        }
        if (diff.empty()) { // @23
            return repeat; // @24
        }
        if (diff.size() != 2) { // @26
            return false; // @27
        }
        int x = diff[0], y = diff[1]; // @29
        return a[x]==b[y] && a[y]==b[x]; // @30
    }
};
%%
auto a=in.line();
in.check(int(a.size())>=1 && a.size()<=40 && all_of(a.begin(),a.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
auto b=in.line();
in.check(int(b.size())>=1 && b.size()<=40 && all_of(b.begin(),b.end(),[](char ch){return ch>='a' && ch<='z';}),"请输入长度为 1 至 40 的小写字母串。");
return s.buddyStrings(a,b);
