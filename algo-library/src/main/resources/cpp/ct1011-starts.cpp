class Solution {
public:
    bool containsPattern(vector<int>& arr, int m, int k) { // @5
        int width=m*k; // @6
        int n=arr.size(); // @7
        for (int start=0; start+width<=n; start++) { // @8
            int offset=m; // @9
            while (offset<width) { // @10
                int ref=start+offset%m; // @11
                if (arr[start+offset]!=arr[ref]) { // @12
                    break; // @13
                }
                offset++; // @15
            }
            if (offset==width) { // @17
                return true; // @18
            }
        }
        return false; // @21
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=2 && int(a.size())<=100,"数量应为 2 至 100 项。");
for(int x:a) in.range(x,1,100);
int m=in.range(in.num(),1,100); return s.containsPattern(a,m,in.range(in.num(),2,100));
