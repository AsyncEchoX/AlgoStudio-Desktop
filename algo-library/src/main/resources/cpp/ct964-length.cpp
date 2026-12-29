class Solution {
public:
    string largestNumber(const vector<int>& cost, int target) { // @5
        string digits = "123456789"; // @6
        vector<int> length(target + 1); // @7
        fill(length.begin(), length.end(), -1); // @8
        length[0] = 0; // @9
        for (int b = 1; b <= target; ++b) { // @10
            for (int j = 0; j < 9; ++j) { // @11
                int prev = b - cost[j]; // @12
                if (prev >= 0 && length[prev] >= 0) { // @13
                    length[b] = max(length[b], length[prev] + 1); // @14
                }
            }
            int size = length[b]; // @17
        }
        if (length[target] < 0) { // @19
            return "0"; // @20
        }
        int size = length[target]; // @22
        string answer(size, ' '); // @23
        int rest = target; // @24
        for (int i = 0; i < size; ++i) { // @25
            for (int j = 8; j >= 0; --j) { // @26
                int prev = rest - cost[j]; // @27
                if (prev >= 0 && length[prev] == length[rest] - 1) { // @28
                    answer[i] = digits[j]; // @29
                    rest = prev; // @30
                    break; // @31
                }
            }
        }
        return answer; // @35
    }
};
%%
auto a=in.ints(); in.range(int(a.size()),9,9);
for(int z:a) in.range(z,1,5000);
int b=in.range(in.num(),1,160);
return s.largestNumber(a, b);
