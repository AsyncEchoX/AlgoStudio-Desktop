class Solution {
public:
    vector<int> pickIndex(vector<int>& weights, vector<int>& tickets) { // @5
        vector<int> ans = vector<int>(); // @6
        for (int ticket : tickets) { // @7
            int remain = ticket; // @8
            for (int i = 0; i < int(weights.size()); ++i) { // @9
                if (remain <= weights[i]) { // @10
                    ans.push_back(i); // @11
                    break; // @12
                }
                remain -= weights[i]; // @14
            }
        }
        return ans; // @17
    }
};
%%
auto weights = in.ints();
auto tickets = in.ints();
in.check(1 <= int(weights.size()) && int(weights.size()) <= 32, "weights 长度应在 1 到 32 之间。"s);
for (int item : weights) {
    in.check(1 <= item && item <= 100000, "weights 每个值应在 1 至 100000 之间。"s);
}
int totalIn = 0;
for (int wIn : weights) {
    totalIn += wIn;
}
in.check(int(tickets.size()) <= 64, "签号最多 64 个。"s);
for (int ticketIn : tickets) {
    in.check(1 <= ticketIn && ticketIn <= totalIn, "签号应在 1 至总权重之间。"s);
}
return s.pickIndex(weights, tickets);
