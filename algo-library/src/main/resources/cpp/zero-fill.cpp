class Solution {
public:
    void moveZeroes(vector<int>& a) { // @5
        int w = 0; // @6
        for (int i = 0; i < int(a.size()); i++) { // @7
            if (a[i] != 0) { // @8
                a[w++] = a[i]; // @9
            }
        }
        while (w < int(a.size())) { // @12
            a[w++] = 0; // @13
        }
        return; // @15
    }
};
%%
auto a = in.ints();
s.moveZeroes(a);
return a;
