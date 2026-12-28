class Solution {
public:
    int firstMissingPositive(vector<int>& a) { // @5
        unordered_set<int> seen; // @6
        for (int i = 0; i < int(a.size()); i++) { // @7
            if (a[i] > 0) { // @8
                seen.insert(a[i]); // @9
            }
        }
        int x = 1; // @12
        while (seen.contains(x)) { // @13
            x++; // @14
        }
        return x; // @16
    }
};
%%
auto a = in.ints();
return s.firstMissingPositive(a);
