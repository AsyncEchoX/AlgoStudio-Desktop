class Solution {
public:
    int findMagicIndex(const vector<int>& a) { // @5
        int n = a.size(); // @6
        for (int i=0;i<n;i++) { // @7
            int x = a[i]; // @8
            if (x==i) { // @9
                return i; // @10
            }
        }
        return -1; // @13
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,-2147483648,2147483647);
in.check(is_sorted(a.begin(),a.end()),"数组须非递减。"); return s.findMagicIndex(a);
