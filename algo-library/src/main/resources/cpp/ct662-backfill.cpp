class Solution {
public:
    u16string replaceSpace(const u16string& s) { // @5
        int n = int(s.size()); // @6
        int size = n; // @7
        for (int i = 0; i < n; ++i) { // @8
            if (s[i] == u' ') { // @9
                size += 2; // @10
            }
        }
        u16string out(size,u' '); // @13
        int write = size; // @14
        for (int i = n - 1; i >= 0; --i) { // @15
            if (s[i] == u' ') { // @16
                write -= 3; // @17
                out[write + 0] = '%'; // @18
                out[write + 1] = '2'; // @19
                out[write + 2] = '0'; // @20
            }
            else { // @22
                write -= 1; // @23
                out[write] = s[i]; // @24
            }
        }
        return out; // @27
    }
};
%%
auto a=in.text();
in.check(a.size()<=64,"文本过长。");
return s.replaceSpace(a);
