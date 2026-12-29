class Solution {
public:
    int lastStoneWeight(vector<int>& stones) { // @5
        int n = int(stones.size()); // @6
        int high = 0; // @7
        for (int w : stones) { // @8
            high = max(high, w); // @9
        }
        vector<int> freq(high + 1); // @11
        for (int w : stones) { // @12
            freq[w] += 1; // @13
        }
        int left = n; // @15
        while (left > 1) { // @16
            while (freq[high] == 0) { // @17
                high -= 1; // @18
            }
            freq[high] -= 1; // @20
            int y = high; // @21
            while (freq[y] == 0) { // @22
                y -= 1; // @23
            }
            freq[y] -= 1; // @25
            left -= 2; // @26
            if (high > y) { // @27
                freq[high - y] += 1; // @28
                left += 1; // @29
            }
        }
        while (high > 0 && freq[high] == 0) { // @32
            high -= 1; // @33
        }
        return high; // @35
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=30,"数据尺寸无效。");
for(int x:a) in.range(x,1,1000);
return s.lastStoneWeight(a);
