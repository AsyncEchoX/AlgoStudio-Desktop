class Solution {
public:
    string largestTimeFromDigits(vector<int>& a) { // @5
        vector<int> digits = a; // @6
        sort(digits.begin(), digits.end()); // @7
        for (int tick = 1439; tick >= 0; --tick) { // @8
            int h = tick / 60, m = tick % 60; // @9
            vector<int> need = {h / 10, h % 10, m / 10, m % 10}; // @10
            sort(need.begin(), need.end()); // @11
            if (digits == need) { // @12
                return to_string(100 + h).substr(1) + ":" + to_string(100 + m).substr(1); // @13
            }
        }
        return string(); // @16
    }
};
%%
auto a=in.ints();
in.range(int(a.size()),4,4);
for(int x:a) in.range(x,0,9);
return s.largestTimeFromDigits(a);
