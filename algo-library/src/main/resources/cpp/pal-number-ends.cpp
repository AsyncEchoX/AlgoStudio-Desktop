class Solution {
public:
    bool isPalindrome(int x) { // @5
        string text = to_string(x); // @6
        int left = 0; // @7
        int right = int(text.size()) - 1; // @8
        while (left < right) { // @9
            if (text[left] != text[right]) { // @10
                return false; // @11
            }
            left += 1; // @13
            right -= 1; // @14
        }
        return true; // @16
    }
};
%%
auto x = in.num();
return s.isPalindrome(x);
