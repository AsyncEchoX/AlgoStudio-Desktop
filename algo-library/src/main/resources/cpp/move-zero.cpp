class Solution {
public:
    void moveZeroes(vector<int>& a) { // @5
        int write = 0; // @6
        for (int read = 0; read < int(a.size()); ++read) { // @7
            if (a[read] != 0) { // @8
                if (write != read) { // @9
                    int tmp = a[write]; // @10
                    a[write] = a[read]; // @11
                    a[read] = tmp; // @12
                }
                ++write; // @14
            }
        }
        return; // @17
    }
};
%%
auto a = in.ints();
s.moveZeroes(a);
return a;
