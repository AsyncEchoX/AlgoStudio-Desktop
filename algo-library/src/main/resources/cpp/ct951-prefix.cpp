class Solution {
public:
    int countTriplets(const vector<int>& a) { // @5
        int n = a.size(); // @6
        int ans = 0; // @7
        unordered_map<int,int> freq; // @8
        unordered_map<int,int> sum; // @9
        freq[0] = 1; // @10
        int x = 0; // @11
        for (int r=1;r<=n;r++) { // @12
            x ^= a[r-1]; // @13
            int count = freq[x]; // @14
            int offsets = sum[x]; // @15
            ans += count*(r-1)-offsets; // @16
            freq[x] = count+1; // @17
            sum[x] = offsets+r; // @18
        }
        return ans; // @20
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=24,"数量应为 1 至 24 项。");
for(int x:a) in.range(x,1,100000000);
return s.countTriplets(a);
