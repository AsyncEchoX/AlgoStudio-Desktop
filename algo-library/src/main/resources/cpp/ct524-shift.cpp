class Solution {
public:
    int findKthPositive(vector<int>& arr, int k) { // @5
        int answer = k; // @6
        for (int i = 0; i < int(arr.size()); ++i) { // @7
            if (arr[i] > answer) { // @8
                break; // @9
            }
            ++answer; // @11
        }
        return answer; // @13
    }
};
%%
auto a = in.ints();
in.range(int(a.size()),1,80);
for (int i=0;i<int(a.size());++i) {
    in.range(a[i],1,1000);
    in.check(i==0 || a[i]>a[i-1],"数组应严格递增。");
}
return s.findKthPositive(a,in.range(in.num(),1,1000));
