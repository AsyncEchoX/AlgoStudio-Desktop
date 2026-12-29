class Solution {
public:
    void wiggleSort(vector<int>& nums) { // @5
        auto a = nums; // @6
        int n = int(a.size()); // @7
        int low = (n + 1) / 2; // @8
        for (int i = 0; i < n; ++i) { // @9
            int rank = 0; // @10
            for (int j = 0; j < n; ++j) { // @11
                if (a[j] < a[i] || (a[j] == a[i] && j < i)) { // @12
                    ++rank; // @13
                }
            }
            int dest = rank < low ? 2 * (low - 1 - rank) : 2 * (n - 1 - rank) + 1; // @16
            nums[dest] = a[i]; // @17
        }
        return; // @19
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
