class Solution {
public:
    vector<int> deckRevealedIncreasing(vector<int>& deck) { // @5
        sort(deck.begin(),deck.end()); // @6
        int n=deck.size(); // @7
        vector<int> out(n); // @8
        deque<int> q; // @9
        for (int i=n-1;i>=0;i--) { // @10
            if (!q.empty()) { // @11
                int last=q.back(); // @12
                q.pop_back(); // 移除已取出的尾项。
                q.push_front(last); // @13
            }
            q.push_front(deck[i]); // @15
        }
        for (int i=0;i<n;i++) { // @17
            out[i]=q.front(); // @18
            q.pop_front(); // 从队列删除顶牌。
        }
        return out; // @20
    }
};
%%
auto a=in.ints();
in.check(int(a.size())>=1 && int(a.size())<=40,"数量应为 1 至 40 项。");
for(int x:a) in.range(x,1,1000000);
in.check(set<int>(a.begin(),a.end()).size()==a.size(),"牌值不能重复。"); return s.deckRevealedIncreasing(a);
