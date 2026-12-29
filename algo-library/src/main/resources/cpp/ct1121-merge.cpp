class Solution {
public:
    vector<vector<int>> simulate(const vector<vector<int>>& ops) { // @5
        Twitter app; // @6
        vector<vector<int>> out; // @7
        for (const auto& op:ops) { // @8
            int u=op[1]; // @9
            if (op[0]==1) { // @10
                app.postTweet(u,op[2]); // @11
            } else if (op[0]==2) { // @12
                out.push_back(app.getNewsFeed(u)); // @13
            } else if (op[0]==3) { // @14
                app.follow(u,op[2]); // @15
            } else { // @16
                app.unfollow(u,op[2]); // @17
            }
        }
        return out; // @20
    }
    struct Twitter { // @22
        unordered_map<int,set<int>> follows; // @23
        vector<int> tweets; // @24
        unordered_map<int,int> latest; // @25
        vector<int> prev; // @26
        void follow(int u,int v) { // @27
            follows[u].insert(v); // @28
        }
        void unfollow(int u,int v) { // @30
            if (follows.count(u)) { // @31
                follows[u].erase(v); // @32
            }
        }
        void postTweet(int u,int tweet) { // @35
            prev.push_back(latest.count(u)?latest.at(u):-1); // @36
            latest[u]=tweets.size(); // @37
            tweets.push_back(tweet); // @38
        }
        vector<int> getNewsFeed(int u) { // @40
            vector<int> answer; // @41
            set<int> users=follows[u]; // @42
            users.insert(u); // @43
            priority_queue<int> heap; // @44
            for (int v:users) { // @45
                if (latest.count(v)) { // @46
                    heap.push(latest.at(v)); // @47
                }
            }
            while (!heap.empty() && answer.size()<10) { // @50
                int i=heap.top(); // @51
                heap.pop(); // 移除堆顶下标。
                answer.push_back(tweets[i]); // @52
                int older=prev[i]; // @53
                if (older>=0) { // @54
                    heap.push(older); // @55
                }
            }
            return answer; // @58
        }
    };
};
%%
auto ops=in.grid();
in.check(ops.size()<=40,"至多四十条操作。");
set<int> ids;
for(const auto& op:ops){
    in.check(op.size()==3,"每行三个整数。");
    int type=in.range(op[0],1,4);
    int u=in.range(op[1],1,500);
    int x=op[2];
    if(type==1) in.check(ids.insert(in.range(x,1,10000)).second,"推文编号不能重复。");
    else if(type==2) in.range(x,0,0);
    else in.check(in.range(x,1,500)!=u,"不能关注或取消自己。");
}
return s.simulate(ops);
