class Solution {
public:
    int minSwapsCouples(vector<int>& row) { // @5
        int n = int(row.size()); // @6
        int ans = 0; // @7
        int pairs = n / 2; // @8
        vector<int> group(pairs); // @9
        for (int i = 0; i < pairs; ++i) { // @10
            group[i] = i; // @11
        }
        for (int i = 0; i < pairs; ++i) { // @13
            int a = group[row[2 * i] / 2]; // @14
            int b = group[row[2 * i + 1] / 2]; // @15
            if (a != b) { // @16
                for (int j = 0; j < pairs; ++j) { // @17
                    if (group[j] == b) { // @18
                        group[j] = a; // @19
                    }
                }
                ans += 1; // @22
            }
        }
        return ans; // @25
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=40,"数据尺寸无效。");
for(int x:a) in.range(x,0,39);
in.check(a.size()%2==0&&set<int>(a.begin(),a.end()).size()==a.size()&&*max_element(a.begin(),a.end())<int(a.size()),"需要偶数长度的合法排列。");
return s.minSwapsCouples(a);
