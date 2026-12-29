class Solution {
public:
    int totalFruit(const vector<int>& fruits) { // @5
        unordered_map<int, int> freq = unordered_map<int, int>(); // @6
        int left = 0; // @7
        int best = 0; // @8
        for (int right = 0; right < int(fruits.size()); ++right) { // @9
            int ch = fruits[right]; // @10
            freq[ch] = (freq.contains(ch) ? freq.at(ch) : 0) + 1; // @11
            while (int(freq.size()) > 2) { // @12
                int drop = fruits[left]; // @13
                freq[drop] -= 1; // @14
                if (freq[drop] == 0) { // @15
                    freq.erase(drop); // @16
                }
                left += 1; // @18
            }
            best = std::max(best, right - left + 1); // @20
        }
        return best; // @22
    }
};
%%
auto a=in.ints();
in.check(a.size()<=60,"至多 60 项。");
for(int x:a) in.range(x,0,100000);
return s.totalFruit(a);
