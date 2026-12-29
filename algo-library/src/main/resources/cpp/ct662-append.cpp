class Solution {
public:
    u16string replaceSpace(const u16string& s) { // @5
        int n = int(s.size()); // @6
        u16string out; // @7
        for (int i = 0; i < n; ++i) { // @8
            if (s[i] == u' ') { // @9
                out += u"%20"; // @10
            }
            else { // @12
                out += s[i]; // @13
            }
        }
        return out; // @16
    }
};
%%
auto a=in.text();
in.check(a.size()<=64,"文本过长。");
return s.replaceSpace(a);
