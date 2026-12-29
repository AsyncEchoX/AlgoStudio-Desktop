class Solution {
public:
    int numRescueBoats(vector<int>& people, int limit) { // @5
        int boats = 0; // @6
        vector<int> freq(limit + 1); // @7
        for (int x : people) { // @8
            ++freq[x]; // @9
        }
        int low = 1; // @11
        int high = limit; // @12
        while (low <= high) { // @13
            while (low <= high && freq[low] == 0) { // @14
                ++low; // @15
            }
            while (low <= high && freq[high] == 0) { // @17
                --high; // @18
            }
            if (low > high) { // @20
                break; // @21
            }
            --freq[high]; // @23
            if (freq[low] > 0 && low + high <= limit) { // @24
                --freq[low]; // @25
            }
            ++boats; // @27
        }
        return boats; // @29
    }
};
%%
auto people = in.ints();
int limit = in.range(in.num(), 1, 100);
in.range(int(people.size()), 1, 48);
for (int x : people) in.range(x, 1, limit);
return s.numRescueBoats(people, limit);
