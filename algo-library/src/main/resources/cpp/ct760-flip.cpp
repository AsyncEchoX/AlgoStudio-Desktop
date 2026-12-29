class Solution {
public:
    void reverseWords(string& a) { // @5
        int n = int(a.size()); // @6
        int start = -1; // @7
        while (start < n) { // @8
            int end = start<0 ? n : start; // @9
            while (end<n && a[end]!=' ') { // @10
                end++; // @11
            }
            int l=max(start,0), r=end-1; // @13
            while (l<r) { // @14
                char t = a[l]; // @15
                a[l] = a[r]; // @16
                a[r] = t; // @17
                l++; // @18
                r--; // @19
            }
            start = start<0 ? 0 : end+1; // @21
        }
        return; // @23
    }
};
%%
auto a=in.line();
in.check(!a.empty() && a.size()<=80 && a.front()!=' ' && a.back()!=' ' && a.find("  ")==string::npos && a.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ")==string::npos,"需要空格分隔的单词，最多 80 字符。");
s.reverseWords(a);
return a;
