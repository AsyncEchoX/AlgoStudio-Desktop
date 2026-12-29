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
        vector<int> authors; // @25
        void follow(int u,int v) { // @26
            follows[u].insert(v); // @27
        }
        void unfollow(int u,int v) { // @29
            if (follows.count(u)) { // @30
                follows[u].erase(v); // @31
            }
        }
        void postTweet(int u,int tweet) { // @34
            authors.push_back(u); // @35
            tweets.push_back(tweet); // @36
        }
        vector<int> getNewsFeed(int u) { // @38
            vector<int> answer; // @39
            int i=int(tweets.size())-1; // @40
            while (i>=0 && answer.size()<10) { // @41
                int v=authors[i]; // @42
                if (v==u || follows[u].count(v)) { // @43
                    answer.push_back(tweets[i]); // @44
                }
                i--; // @46
            }
            return answer; // @48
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
