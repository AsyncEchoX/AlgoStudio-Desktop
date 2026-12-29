class Solution {
public:
    int findSpecialInteger(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        int gap = n / 4; // @7
        for (int i = 0; i < n - gap; ++i) { // @8
            int j = i + gap; // @9
            if (arr[i] == arr[j]) { // @10
                return arr[i]; // @11
            }
        }
        return -1; // @14
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,0,100000);
int hits=0;
for(int i=0;i<int(a.size());i++){
    in.check(i==0||a[i-1]<=a[i],"数组必须非递减。");
    if((i==0||a[i]!=a[i-1])&&i+a.size()/4<a.size()&&a[i]==a[i+a.size()/4]) ++hits;
}
in.check(hits==1,"必须有唯一的符合条件值。");
return s.findSpecialInteger(a);
