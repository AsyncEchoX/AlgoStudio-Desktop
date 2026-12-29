class Solution {
public:
    int findContentChildren(const vector<int>& g, vector<int>& s) { // @5
        int count = 0; // @6
        for (int need : g) { // @7
            int best = -1; // @8
            for (int j = 0; j < int(s.size()); j++) { // @9
                if (s[j] >= need && (best < 0 || s[j] < s[best])) { // @10
                    best = j; // @11
                }
            }
            if (best >= 0) { // @14
                s[best] = 0; // @15
                count++; // @16
            }
        }
        return count; // @19
    }
};
%%
auto g = in.ints();
auto a = in.ints();
for (int x : g) in.check(x > 0, "胃口必须是正整数");
for (int x : a) in.check(x > 0, "尺寸必须是正整数");
return s.findContentChildren(g, a);
