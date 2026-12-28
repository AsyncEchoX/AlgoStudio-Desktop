class Solution {
public:
    int coinChange(vector<int>& coins, int amount) { // @5
        vector<int> dist(amount + 1); // @6
        fill(dist.begin(), dist.end(), -1); // @7
        dist[0] = 0; // @8
        deque<int> q; // @9
        q.push_back(0); // @10
        while (!q.empty()) { // @11
            int x = q.front(); q.pop_front(); // @12
            if (x == amount) { // @13
                return dist[x]; // @14
            }
            for (int coin : coins) { // @16
                if (coin <= amount - x && dist[x + coin] == -1) { // @17
                    dist[x + coin] = dist[x] + 1; // @18
                    q.push_back(x + coin); // @19
                }
            }
        }
        return -1; // @23
    }
};
%%
auto coins = in.ints();
int amount = in.range(in.num(), 0, 60);
in.check(coins.size() <= 10 && set<int>(coins.begin(), coins.end()).size() == coins.size(), "硬币面额不超过 10 种且互不相同");
for (int c : coins) in.check(c > 0, "硬币面额必须是正整数");
return s.coinChange(coins, amount);
