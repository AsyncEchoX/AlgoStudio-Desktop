class Solution {
public:
    string largestTimeFromDigits(vector<int>& a) { // @5
        int best = -1; // @6
        for (int i = 0; i < 4; ++i) { // @7
            for (int j = 0; j < 4; ++j) { // @8
                if (i == j) { // @9
                    continue; // @10
                }
                int hour = 10 * a[i] + a[j]; // @12
                for (int k = 0; k < 4; ++k) { // @13
                    if (k == i || k == j) { // @14
                        continue; // @15
                    }
                    int minute = 10 * a[k] + a[6 - i - j - k]; // @17
                    if (hour < 24 && minute < 60) { // @18
                        best = max(best, 60 * hour + minute); // @19
                    }
                }
            }
        }
        if (best < 0) { // @24
            return string(); // @25
        }
        int h = best / 60, m = best % 60; // @27
        return to_string(100 + h).substr(1) + ":" + to_string(100 + m).substr(1); // @28
    }
};
%%
auto a=in.ints();
in.range(int(a.size()),4,4);
for(int x:a) in.range(x,0,9);
return s.largestTimeFromDigits(a);
