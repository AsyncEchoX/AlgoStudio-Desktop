class Solution {
public:
    void reverseWords(string& a) { // @5
        int n = int(a.size()); // @6
        int start = 0; // @7
        while (start<n) { // @8
            int p = n-1; // @9
            while (p>start && a[p-1]!=' ') { // @10
                p--; // @11
            }
            if (p==start) { // @13
                break; // @14
            }
            for (int i=p; i<=n; i++) { // @16
                int j = min(i,n-1); // @17
                char c = a[j]; // @18
                while (j>start) { // @19
                    a[j] = a[j-1]; // @20
                    j--; // @21
                }
                a[start] = c; // @23
                start++; // @24
            }
        }
        return; // @27
    }
};
%%
auto a=in.line();
in.check(!a.empty() && a.size()<=80 && a.front()!=' ' && a.back()!=' ' && a.find("  ")==string::npos && a.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ")==string::npos,"需要空格分隔的单词，最多 80 字符。");
s.reverseWords(a);
return a;
