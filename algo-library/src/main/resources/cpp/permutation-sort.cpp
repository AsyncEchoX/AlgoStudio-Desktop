class Solution {
public:
    void nextPermutation(vector<int>& a) { // @5
        int i = int(a.size()) - 2; // @6
        while (i >= 0 && a[i] >= a[i+1]) { // @7
            i--; // @8
        }
        if (i >= 0) { // @10
            int j = int(a.size()) - 1; // @11
            while (a[j] <= a[i]) j--; // @12
            int tmp = a[i]; // @13
            a[i] = a[j]; // @14
            a[j] = tmp; // @15
        }
        int from = max(0, i + 1); // @17
        sort(a.begin()+from, a.end()); // @18
        return; // @19
    }
};
%%
auto a = in.ints();
s.nextPermutation(a);
return a;
