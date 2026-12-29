class Solution {
public:
    int numRabbits(vector<int>& answers) { // @5
        unordered_map<int, int> seats = unordered_map<int, int>(); // @6
        int result = 0; // @7
        for (int x : answers) { // @8
            if ((seats.contains(x) ? seats.at(x) : 0) == 0) { // @9
                result += x + 1; // @10
                seats[x] = x; // @11
            } else { // @12
                seats[x] -= 1; // @13
            }
        }
        return result; // @16
    }
};
%%
auto answers = in.ints();
in.check(0 <= int(answers.size()) && int(answers.size()) <= 60, "answers 长度应在 0 到 60 之间。"s);
for (int item : answers) {
    in.check(0 <= item && item <= 1000000, "answers 每个值应在 0 至 1000000 之间。"s);
}
return s.numRabbits(answers);
