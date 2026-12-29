class Solution {
public:
    int findSpecialInteger(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        int gap = n / 4; // @7
        for (int part = 1; part <= 3; ++part) { // @8
            int pos = part * n / 4; // @9
            int x = arr[pos]; // @10
            int lo = 0; // @11
            int hi = pos; // @12
            while (lo < hi) { // @13
                int mid = (lo + hi) / 2; // @14
                if (arr[mid] < x) { // @15
                    lo = mid + 1; // @16
                } else { // @17
                    hi = mid; // @18
                }
            }
            int end = lo + gap; // @21
            if (end < n && arr[end] == x) { // @22
                return x; // @23
            }
        }
        return -1; // @26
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
