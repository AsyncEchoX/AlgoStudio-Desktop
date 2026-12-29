class Solution {
public:
    int numRescueBoats(vector<int>& people, int limit) { // @5
        int boats = 0; // @6
        vector<int> weights = people; // @7
        sort(weights.begin(), weights.end()); // @8
        int left = 0; // @9
        int right = int(weights.size()) - 1; // @10
        while (left <= right) { // @11
            if (left < right && weights[left] + weights[right] <= limit) { // @12
                ++left; // @13
            }
            --right; // @15
            ++boats; // @16
        }
        return boats; // @18
    }
};
%%
auto people = in.ints();
int limit = in.range(in.num(), 1, 100);
in.range(int(people.size()), 1, 48);
for (int x : people) in.range(x, 1, limit);
return s.numRescueBoats(people, limit);
