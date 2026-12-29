class Solution {
public:
    int longestDecomposition(const string& text) { // @5
        int n = int(text.size()); // @6
        int l = 0; // @7
        int r = n; // @8
        int count = 0; // @9
        while (l < r) { // @10
            int size = 1; // @11
            bool found = false; // @12
            while (2 * size <= r - l && found == false) { // @13
                int j = 0; // @14
                while (j < size && text[l + j] == text[r - size + j]) { // @15
                    ++j; // @16
                }
                found = j == size; // @18
                if (found == false) { // @19
                    ++size; // @20
                }
            }
            if (found) { // @23
                l += size; // @24
                r -= size; // @25
                count += 2; // @26
            } else { // @27
                ++count; // @28
                l = r; // @29
            }
        }
        return count; // @32
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,80);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.longestDecomposition(a);
