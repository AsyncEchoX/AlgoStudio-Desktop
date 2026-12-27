class Solution {
public:
    int subarraySum(const vector<int>& a, int k) { // @5
        unordered_map<long long, int> freq; // @6
        freq[0] = 1; // @7
        long long sum = 0; // @8
        int ans = 0; // @9
        for (int i = 0; i < int(a.size()); ++i) { // @10
            sum += a[i]; // @11
            int hits = freq.contains(sum - k) ? freq.at(sum - k) : 0; // @12
            ans += hits; // @13
            ++freq[sum]; // @14 先统计以当前位置为右端的答案，再加入新的前缀
        }
        return ans; // @16
    }
};
%%
auto a = in.ints();
return s.subarraySum(a, in.num());
