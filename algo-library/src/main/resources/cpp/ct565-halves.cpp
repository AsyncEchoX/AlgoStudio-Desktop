class Solution {
public:
    void wiggleSort(vector<int>& nums) { // @5
        auto a = nums; // @6
        int n = int(a.size()); // @7
        int low = (n + 1) / 2; // @8
        sort(a.begin(), a.end()); // @9
        for (int i = 0; i < n; ++i) { // @10
            int src = (i % 2 == 0 ? low : n) - 1 - i / 2; // @11
            nums[i] = a[src]; // @12
        }
        return; // @14
    }
};
%%
auto a=in.ints();
in.range(int(a.size()),1,60);
auto b=a;
sort(b.begin(),b.end());
int n=int(a.size());
for(int i=0;i<n/2;++i) in.check(b[(n-1)/2-i]<b[n-1-i],"无法满足严格摆动。");
s.wiggleSort(a);
return a;
