class Solution {
public:
    vector<int> sortByBits(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        vector<int> answer(n); // @7
        int base = 10001; // @8
        for (int i = 0; i < n; ++i) { // @9
            int bits = popcount(unsigned(arr[i])); // @10
            answer[i] = bits * base + arr[i]; // @11
        }
        sort(answer.begin(), answer.end()); // @13
        for (int i = 0; i < n; ++i) { // @14
            answer[i] %= base; // @15
        }
        return answer; // @17
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,0,10000);
return s.sortByBits(a);
