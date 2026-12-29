class Solution {
public:
    int reverse(int x) { // @5
        string text = to_string(x); // @6
        long long value = 0LL; // @7
        for (int i = int(text.size()) - 1; i > -1; --i) { // @8
            if (text[i] == '-') { // @9
                value = -value; // @10
            } else { // @11
                value = value * 10 + (text[i] - '0'); // @12
            }
        }
        if (value < -2147483648LL || value > 2147483647) { // @15
            return 0; // @16
        }
        return static_cast<int>(value); // @18
    }
};
%%
auto x = in.num();
return s.reverse(x);
