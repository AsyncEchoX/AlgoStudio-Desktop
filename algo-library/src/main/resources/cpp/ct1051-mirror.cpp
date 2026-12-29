class Solution {
public:
    int lastRemaining(int n) { // @5
        vector<int> sizes(32); // @6
        int depth = 0; // @7
        int size = n; // @8
        while (size > 1) { // @9
            size /= 2; // @10
            sizes[depth] = size; // @11
            ++depth; // @12
        }
        int pos = 1; // @14
        while (depth > 0) { // @15
            --depth; // @16
            int m = sizes[depth]; // @17
            int original = m + 1 - pos; // @18
            pos = 2 * original; // @19
        }
        return pos; // @21
    }
};
%%
int a=in.range(in.num(),1,1000000000);
return s.lastRemaining(a);
