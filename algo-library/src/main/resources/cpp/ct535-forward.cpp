class Solution {
public:
    int lengthOfLastWord(const string& s) { // @5
        int size = 0; // @6
        for (int i = 0; i < int(s.size()); ++i) { // @7
            if (s[i] != ' ') { // @8
                if (i == 0 || s[i - 1] == ' ') { // @9
                    size = 0; // @10
                }
                ++size; // @12
            }
        }
        return size; // @15
    }
};
%%
auto a=in.line();
in.range(int(a.size()),1,120);
bool found=false;
for (char ch:a) {
    bool letter=(ch>='a' && ch<='z') || (ch>='A' && ch<='Z');
    in.check(letter || ch==' ',"仅允许字母和空格。");
    found=found || letter;
}
in.check(found,"至少包含一个字母。");
return s.lengthOfLastWord(a);
