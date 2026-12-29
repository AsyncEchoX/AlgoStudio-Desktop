class Solution {
public:
    int missingNumber(vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        long long pair = (long long) arr[0] + arr[n - 1]; // @7
        long long rest = pair * (n + 1) / 2; // @8
        for (int x : arr) { // @9
            rest -= x; // @10
        }
        return int(rest); // @12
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
