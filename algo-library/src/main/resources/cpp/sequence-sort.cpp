class Solution {
public:
    int longestConsecutive(vector<int>& a) { // @5
        int best = 0, len = 0; // @6
        sort(a.begin(), a.end()); // @7
        for (int i = 0; i < int(a.size()); i++) { // @8
            if (i > 0 && a[i] == a[i - 1]) { // @9
                continue; // @10
            }
            len = i > 0 && 1LL * a[i] - a[i - 1] == 1 ? len + 1 : 1; // @12
            best = max(best, len); // @13
        }
        return best; // @15
    }
};
%%
auto a = in.ints();
return s.longestConsecutive(a);
