class Solution {
public:
    vector<int> sortByBits(const vector<int>& arr) { // @5
        int n = int(arr.size()); // @6
        vector<int> answer(n); // @7
        vector<vector<int>> buckets; // @8
        for (int b = 0; b <= 14; ++b) { // @9
            buckets.emplace_back(); // @10
        }
        for (int i = 0; i < n; ++i) { // @12
            int x = arr[i]; // @13
            int bits = 0; // @14
            while (x > 0) { // @15
                x &= x - 1; // @16
                ++bits; // @17
            }
            auto& bucket = buckets[bits]; // @19
            int pos = int(bucket.size()); // @20
            while (pos > 0 && bucket[pos - 1] > arr[i]) { // @21
                --pos; // @22
            }
            bucket.insert(bucket.begin() + pos, arr[i]); // @24
        }
        int pos = 0; // @26
        for (const auto& bucket : buckets) { // @27
            for (int value : bucket) { // @28
                answer[pos] = value; // @29
                ++pos; // @30
            }
        }
        return answer; // @33
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),1,64);
for(int z:a) in.range(z,0,10000);
return s.sortByBits(a);
