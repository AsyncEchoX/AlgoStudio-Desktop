class Solution {
public:
    int longestConsecutive(vector<int>& a) { // @5
        unordered_map<long long,int> length; // @6
        int best = 0; // @7
        for (int i = 0; i < int(a.size()); i++) { // @8
            long long x = a[i]; // @9
            if (length.contains(x)) { // @10
                continue; // @11
            }
            int left = length.contains(x - 1) ? length[x - 1] : 0; // @13
            int right = length.contains(x + 1) ? length[x + 1] : 0; // @14
            int size = left + 1 + right; // @15
            length[x] = size; // @16
            length[x - left] = size; // @17
            length[x + right] = size; // @18
            best = max(best, size); // @19
        }
        return best; // @21
    }
};
%%
auto a = in.ints();
return s.longestConsecutive(a);
