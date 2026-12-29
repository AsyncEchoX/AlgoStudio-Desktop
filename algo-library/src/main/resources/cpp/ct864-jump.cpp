class Solution {
public:
    int findMagicIndex(const vector<int>& a) { // @5
        int n = a.size(); // @6
        int i = 0; // @7
        while (i<n) { // @8
            int x = a[i]; // @9
            if (x==i) { // @10
                return i; // @11
            }
            i = max(i+1,x); // @13
        }
        return -1; // @15
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,-2147483648,2147483647);
in.check(is_sorted(a.begin(),a.end()),"数组须非递减。"); return s.findMagicIndex(a);
