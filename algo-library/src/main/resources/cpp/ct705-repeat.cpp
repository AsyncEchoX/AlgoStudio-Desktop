class Solution {
public:
    int maxRepeating(const string& sequence, const string& word) { // @5
        int n = int(sequence.size()); // @6
        int m = int(word.size()); // @7
        int best = 0; // @8
        string repeat = ""; // @9
        while (int(repeat.size()) + m <= n) { // @10
            repeat += word; // @11
            bool hit = sequence.find(repeat) != string::npos; // @12
            if (!hit) { // @13
                break; // @14
            }
            ++best; // @16
        }
        return best; // @18
    }
};
%%
auto a=in.line(); in.range(int(a.size()),1,48);
for(char ch:a) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
auto b=in.line(); in.range(int(b.size()),1,16);
for(char ch:b) in.check(ch>='a' && ch<='z',"请检查字符串字符。");
return s.maxRepeating(a, b);
