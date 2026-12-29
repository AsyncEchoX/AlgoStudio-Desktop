class Solution {
public:
    int missingNumber(vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        long long step = ((long long) arr[n - 1] - arr[0]) / n; // @7
        if (step == 0) { // @8
            return arr[0]; // @9
        }
        int lo = 1; // @11
        int hi = n - 1; // @12
        while (lo < hi) { // @13
            int mid = (lo + hi) / 2; // @14
            long long expect = arr[0] + mid * step; // @15
            if (arr[mid] == expect) { // @16
                lo = mid + 1; // @17
            }
            else { // @19
                hi = mid; // @20
            }
        }
        return int(arr[0] + lo * step); // @23
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=3 && int(a.size())<=40,"数据尺寸无效。");
for(int x:a) in.range(x,-2147483648,2147483647);
int n=int(a.size());long long gap=(long long)a[n-1]-a[0];
in.check(gap % n == 0,"原数列需要整数公差。");
long long step=gap/n;int twice=0;
for(int i=1;i<n;i++){long long x=(long long)a[i]-a[i-1];in.check(x==step||x==2*step,"相邻差无效。");if(x!=step)twice++;}


in.check(step == 0 || twice == 1,"缺失项必须在内部。");
return s.missingNumber(a);
