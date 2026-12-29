class Solution {
public:
    vector<int> pickIndex(vector<int>& weights, vector<int>& tickets) { // @5
        vector<int> prefix = vector<int>(int(weights.size())); // @6
        int total = 0; // @7
        for (int i = 0; i < int(weights.size()); ++i) { // @8
            total += weights[i]; // @9
            prefix[i] = total; // @10
        }
        vector<int> ans = vector<int>(); // @12
        for (int ticket : tickets) { // @13
            int left = 0; // @14
            int right = int(prefix.size()) - 1; // @15
            while (left < right) { // @16
                int mid = (left + right) / 2; // @17
                if (prefix[mid] < ticket) { // @18
                    left = mid + 1; // @19
                } else { // @20
                    right = mid; // @21
                }
            }
            ans.push_back(left); // @24
        }
        return ans; // @26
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
