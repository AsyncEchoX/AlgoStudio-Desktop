class Solution {
public:
    int thirdMax(vector<int>& nums) { // @5
        vector<int> a = nums; // @6
        sort(a.begin(), a.end()); // @7
        int rank = 1; // @8
        for (int i = int(a.size()) - 2; i >= 0; --i) { // @9
            if (a[i] != a[i + 1]) { // @10
                ++rank; // @11
                if (rank == 3) { // @12
                    return a[i]; // @13
                }
            }
        }
        return a.back(); // @17
    }
};
%%
auto a = in.ints();
in.range(int(a.size()), 1, 80);
return s.thirdMax(a);
