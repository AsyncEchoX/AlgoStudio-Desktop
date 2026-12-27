class Solution {
public:
    int search(const vector<int>& a, int target) { // @5
        for (int i = 0; i < int(a.size()); ++i) { // @6
            if (a[i] == target) { // @7
                return i; // @8
            }
        }
        return -1; // @11
    }
};
%%
auto a = in.ints();
return s.search(a, in.num());
