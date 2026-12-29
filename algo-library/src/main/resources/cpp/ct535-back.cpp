class Solution {
public:
    int lengthOfLastWord(const string& s) { // @5
        int end = int(s.size()); // @6
        while (end > 0 && s[end - 1] == ' ') { // @7
            --end; // @8
        }
        int start = end; // @10
        while (start > 0 && s[start - 1] != ' ') { // @11
            --start; // @12
        }
        return end - start; // @14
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
