class Solution {
public:
    int numRabbits(vector<int>& answers) { // @5
        sort(answers.begin(), answers.end()); // @6
        int result = 0; // @7
        int i = 0; // @8
        while (i < int(answers.size())) { // @9
            int j = i + 1; // @10
            while (j < int(answers.size()) && answers[j] == answers[i]) { // @11
                j += 1; // @12
            }
            int size = answers[i] + 1; // @14
            int groups = (j - i + size - 1) / size; // @15
            result += groups * size; // @16
            i = j; // @17
        }
        return result; // @19
    }
};
%%
auto answers = in.ints();
in.check(0 <= int(answers.size()) && int(answers.size()) <= 60, "answers 长度应在 0 到 60 之间。"s);
for (int item : answers) {
    in.check(0 <= item && item <= 1000000, "answers 每个值应在 0 至 1000000 之间。"s);
}
return s.numRabbits(answers);
