class Solution {
public:
    int minSwapsCouples(vector<int>& row) { // @5
        int n = int(row.size()); // @6
        int ans = 0; // @7
        int pairs = n / 2; // @8
        vector<int> pos(n); // @9
        for (int i = 0; i < n; ++i) { // @10
            pos[row[i]] = i; // @11
        }
        for (int g = 0; g < pairs; ++g) { // @13
            int i = 2 * g; // @14
            int mate = row[i] ^ 1; // @15
            if (row[i + 1] != mate) { // @16
                int j = pos[mate]; // @17
                int moved = row[i + 1]; // @18
                row[i + 1] = mate; // @19
                row[j] = moved; // @20
                pos[mate] = i + 1; // @21
                pos[moved] = j; // @22
                ans += 1; // @23
            }
        }
        return ans; // @26
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=40,"数据尺寸无效。");
for(int x:a) in.range(x,0,39);
in.check(a.size()%2==0&&set<int>(a.begin(),a.end()).size()==a.size()&&*max_element(a.begin(),a.end())<int(a.size()),"需要偶数长度的合法排列。");
return s.minSwapsCouples(a);
