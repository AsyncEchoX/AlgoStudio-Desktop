class Solution {
public:
    void moveZeroes(vector<int>& a) { // @5
        int w = 0; // @6
        vector<int> b(int(a.size())); // @7
        for (int i = 0; i < int(a.size()); i++) { // @8
            if (a[i] != 0) { // @9
                b[w++] = a[i]; // @10
            }
        }
        for (int i = 0; i < int(a.size()); i++) { // @13
            a[i] = b[i]; // @14
        }
        return; // @16
    }
};
%%
auto a = in.ints();
s.moveZeroes(a);
return a;
