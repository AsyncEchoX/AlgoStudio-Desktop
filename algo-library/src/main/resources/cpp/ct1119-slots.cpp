class Solution {
public:
    vector<int> deckRevealedIncreasing(vector<int>& deck) { // @5
        sort(deck.begin(),deck.end()); // @6
        int n=deck.size(); // @7
        vector<int> out(n); // @8
        deque<int> q; // @9
        for (int i=0;i<n;i++) { // @10
            q.push_back(i); // @11
        }
        for (int card:deck) { // @13
            int pos=q.front(); // @14
            q.pop_front(); // 移除已经取出的队首。
            out[pos]=card; // @15
            if (!q.empty()) { // @16
                int moved=q.front(); // @17
                q.pop_front(); // 移除队首。
                q.push_back(moved); // @18
            }
        }
        return out; // @21
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,1,1000000);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"牌值不能重复。"); return s.deckRevealedIncreasing(a);
